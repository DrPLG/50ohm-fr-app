import 'dart:convert';
import 'dart:io';

import 'package:flutter/services.dart';
import 'package:flutter_math_fork/flutter_math.dart';
import 'package:flutter_math_fork/tex.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:fuenfzigohm/custom_libs/json.dart';
import 'package:fuenfzigohm/custom_libs/solution_index.dart';
import 'package:fuenfzigohm/exam/exam_simulation.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  late List<ExamCatalogQuestion> catalog;

  setUpAll(() async {
    catalog = buildExamCatalog(jsonDecode(
        await rootBundle.loadString('assets/questions/Questions.json')));
  });

  test('chaque parcours contient les questions de ses épreuves', () async {
    for (final entry in {'R': 'R', 'T': 'T', 'RT': 'RT'}.entries) {
      final data = jsonDecode(await rootBundle
          .loadString('assets/questions/${entry.key}.json'));
      expect(
        Json(data).getAllQuestionIds(-1).toSet(),
        catalog.where((q) => entry.value.contains(q.part)).map((q) => q.id)
            .toSet(),
      );
    }
  });

  test('toutes les formules sont lisibles par le moteur de rendu', () {
    final errors = <String>[];
    for (final question in catalog) {
      for (final key in [
        'question', 'answer_a', 'answer_b', 'answer_c', 'answer_d', //
        'explanation',
      ]) {
        final parts = (question.data[key] ?? '').toString().split(r'$');
        if (parts.length.isEven) errors.add('${question.id} $key : \$ impair');
        for (var i = 1; i < parts.length; i += 2) {
          try {
            TexParser(parts[i], const TexParserSettings()).parse();
          } catch (error) {
            errors.add('${question.id} $key : ${parts[i]} → $error');
          }
        }
      }
    }
    expect(errors, isEmpty, reason: errors.join('\n'));
  });

  testWidgets('toutes les figures existent et se lisent', (tester) async {
    final names = <String>{
      for (final q in catalog)
        for (final key in ['question', 'a', 'b', 'c', 'd'])
          if (q.data['picture_$key'] != null) q.data['picture_$key'].toString(),
    };
    expect(names.length, greaterThan(500));
    final errors = <String>[];
    await tester.runAsync(() async {
      for (final name in names) {
        final svg = File('assets/svgs/$name.svg');
        if (!svg.existsSync()) {
          if (!File('assets/svgs/$name.png').existsSync()) errors.add(name);
          continue;
        }
        try {
          final info = await vg.loadPicture(
              SvgStringLoader(svg.readAsStringSync()), null);
          if (info.size.isEmpty) errors.add('$name vide');
          info.picture.dispose();
        } catch (error) {
          errors.add('$name : $error');
        }
      }
    });
    expect(errors, isEmpty, reason: errors.join('\n'));
  });

  test('chaque question française a une explication, chaque corrigé une question', () async {
    await SolutionIndex.load();
    for (final q in catalog) {
      if (q.isTranslated) continue;
      expect(q.data['explanation'], isNotEmpty, reason: q.id);
      expect(q.data['source'], isNotEmpty, reason: q.id);
    }
    final ids = {for (final q in catalog) q.id};
    expect(SolutionIndex.questionIds, hasLength(270));
    expect(ids.containsAll(SolutionIndex.questionIds), isTrue);
    expect(SolutionIndex.blocksFor('AB101'), isNotEmpty);
  });
}
