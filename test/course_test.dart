import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_math_fork/tex.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hive_ce/hive.dart';

import 'package:fuenfzigohm/course/course.dart';
import 'package:fuenfzigohm/custom_libs/database.dart';
import 'package:fuenfzigohm/learning_state/learning_state_repository.dart';
import 'package:fuenfzigohm/screens/lesson.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  late Course course;
  late Box settings, events;

  setUpAll(() async {
    course = await Course.load();
    // Boîtes en mémoire : rien n'est écrit sur le disque.
    settings = await Hive.openBox('settings', bytes: Uint8List(0));
    events = await Hive.openBox('events', bytes: Uint8List(0));
  });

  test('formules, figures et questions du cours sont valides', () async {
    final texts = <String>[];
    void visit(Object? node) {
      if (node is List) node.forEach(visit);
      if (node is! Map) return;
      if (node['m'] != null) texts.add(node['m'] as String);
      if (node['tex'] != null) texts.add(node['tex'] as String);
      if (node['type'] == 'question') {
        expect(course.questions, contains(node['id']));
      }
      node.values.forEach(visit);
    }

    for (final lesson in course.chapters.expand((c) => c.lessons)) {
      for (final step in lesson.steps) {
        visit(step.blocks);
        for (final block in step.blocks.where((b) => b['type'] == 'figure')) {
          await rootBundle.loadString('assets/svgs/${block['id']}.svg');
        }
      }
      visit(lesson.objective);
      visit(lesson.keyPoints);
    }
    expect(texts, isNotEmpty);
    for (final tex in texts) {
      expect(() => TexParser(tex, const TexParserSettings()).parse(),
          returnsNormally, reason: tex);
    }
  });

  testWidgets('une leçon se lit jusqu’au bout sur un petit écran',
      (tester) async {
    await tester.binding.setSurfaceSize(const Size(320, 640));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final lesson = course.chapters.first.lessons.first;

    await tester.pumpWidget(MaterialApp(
      builder: (context, child) => MediaQuery(
        data: MediaQuery.of(context)
            .copyWith(textScaler: const TextScaler.linear(1.5)),
        child: DatabaseWidget(
          settings_database: settings,
          prog_database: settings,
          bookmarks_database: settings,
          learningStateRepository:
              LearningStateRepository(eventsBox: events, settingsBox: settings),
          child: child!,
        ),
      ),
      home: LessonPage(lesson: lesson, questions: course.questions),
    ));

    final answer = find.byKey(const ValueKey('NA203-a'));
    await tester.ensureVisible(answer);
    await tester.pumpAndSettle();
    await tester.tap(answer);
    await tester.pumpAndSettle();
    expect(find.text('Bonne réponse !'), findsOneWidget);
    // Une seconde réponse n'est pas prise en compte.
    await tester.tap(find.byKey(const ValueKey('NA203-b')),
        warnIfMissed: false);
    expect(events.length, 1);

    for (var i = 1; i < lesson.pageCount; i++) {
      await tester.tap(find.byType(FilledButton));
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull, reason: 'étape ${i + 1}');
      expect(find.text('${i + 1} / ${lesson.pageCount}'), findsOneWidget);
    }
    expect(find.text('Terminer la leçon'), findsOneWidget);
    expect(find.textContaining('1 bonne réponse sur 1'), findsOneWidget);
    await tester.tap(find.byType(FilledButton));
    expect(CourseProgress(settings).isDone(lesson.id), isTrue);
  });
}
