import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_math_fork/tex.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hive_ce/hive.dart';

import 'package:fuenfzigohm/course/course.dart';
import 'package:fuenfzigohm/custom_libs/database.dart';
import 'package:fuenfzigohm/learning_state/learning_state_repository.dart';
import 'package:fuenfzigohm/screens/course.dart';
import 'package:fuenfzigohm/screens/lesson.dart';
import 'package:fuenfzigohm/widgets/course_blocks.dart';
import 'package:fuenfzigohm/widgets/course_question.dart';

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
    final figures = <Map>[];
    void visit(Object? node) {
      if (node is List) node.forEach(visit);
      if (node is! Map) return;
      if (node['m'] != null) texts.add(node['m'] as String);
      if (node['type'] == 'formule') {
        texts.addAll((node['lignes'] as List).cast<String>());
      }
      if (node['type'] == 'figure') figures.add(node);
      if (node['type'] == 'question') {
        expect(course.questions, contains(node['id']));
      }
      node.values.forEach(visit);
    }

    for (final lesson in course.chapters.expand((c) => c.lessons)) {
      for (final step in lesson.steps) {
        visit(step.blocks);
      }
      visit(lesson.objective);
      visit(lesson.keyPoints);
    }
    for (final figure in figures) {
      expect(figure['description'], isNotEmpty);
      await rootBundle.load(figure['photo'] == true
          ? 'assets/cours/${figure['id']}.jpg'
          : 'assets/svgs/${figure['id']}.svg');
    }
    expect(texts, isNotEmpty);
    for (final tex in texts) {
      expect(tex, isNot(matches(r'\\mathrm\{[^{}]*=')), reason: tex);
      expect(() => TexParser(tex, const TexParserSettings()).parse(),
          returnsNormally,
          reason: tex);
    }
  });

  Widget app(Widget home) => MaterialApp(
        builder: (context, child) => MediaQuery(
          data: MediaQuery.of(context)
              .copyWith(textScaler: const TextScaler.linear(1.5)),
          child: DatabaseWidget(
            settings_database: settings,
            prog_database: settings,
            bookmarks_database: settings,
            learningStateRepository: LearningStateRepository(
                eventsBox: events, settingsBox: settings),
            child: child!,
          ),
        ),
        home: home,
      );

  testWidgets('une leçon se lit jusqu’au bout sur un petit écran',
      (tester) async {
    await tester.binding.setSurfaceSize(const Size(320, 640));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final lesson = course.chapters.first.lessons
        .firstWhere((lesson) => lesson.id == 'ohmsches_gesetz');

    await tester.pumpWidget(
        app(LessonPage(lesson: lesson, questions: course.questions)));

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

  testWidgets('les chapitres du sommaire se déplient et se replient',
      (tester) async {
    await tester.binding.setSurfaceSize(const Size(320, 20000));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final chapter = course.chapters.last;
    final header = find.byKey(ValueKey('chapitre-${chapter.title}'));
    await tester.runAsync(() async {
      await tester.pumpWidget(app(const CoursePage()));
      // Le cours se charge plus ou moins vite selon la machine.
      for (var i = 0; i < 100 && header.evaluate().isEmpty; i++) {
        await Future<void>.delayed(const Duration(milliseconds: 100));
        await tester.pump();
      }
    });
    await tester.pumpAndSettle();
    final lesson = find.text(chapter.lessons.first.title);
    expect(lesson, findsNothing);
    await tester.tap(header);
    await tester.pumpAndSettle();
    expect(lesson, findsOneWidget);
    await tester.tap(header);
    await tester.pumpAndSettle();
    expect(lesson, findsNothing);
  });

  testWidgets('chaque leçon s’affiche et se corrige sans débordement',
      (tester) async {
    await tester.binding.setSurfaceSize(const Size(320, 640));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    for (final lesson in course.chapters.expand((c) => c.lessons)) {
      for (final step in lesson.steps) {
        final questions = [
          for (final block in step.blocks)
            if (block['type'] == 'question') block['id'] as String
        ];
        await tester.pumpWidget(app(Scaffold(
          key: UniqueKey(),
          body: SingleChildScrollView(
            child: CourseBlocks(
              step.blocks,
              questionBuilder: (block) => CourseQuestion(
                question: course.questions[block['id']]!,
                explanation:
                    (block['corrige'] as List?)?.cast<Map<String, dynamic>>(),
                onAnswered: (_) {},
              ),
            ),
          ),
        )));
        await tester.pumpAndSettle();
        for (final id in questions) {
          final answer = find.byKey(ValueKey('$id-a'));
          await tester.ensureVisible(answer);
          await tester.pumpAndSettle();
          // Près du haut : une réponse longue peut dépasser l’écran.
          await tester.tapAt(
              tester.getTopLeft(answer) + const Offset(30, 20));
          await tester.pumpAndSettle();
        }
        expect(tester.takeException(), isNull,
            reason: '${lesson.id}, ${step.title}');
        expect(find.text('Bonne réponse !'), findsNWidgets(questions.length),
            reason: '${lesson.id}, ${step.title}');
      }
    }
  });
}
