import 'dart:convert';
import 'dart:math';

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:fuenfzigohm/exam/exam_simulation.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  late List<ExamCatalogQuestion> catalog;

  setUpAll(() async {
    catalog = buildExamCatalog(jsonDecode(
        await rootBundle.loadString('assets/questions/Questions.json')));
  });

  test('le catalogue couvre les 20 familles', () {
    expect(catalog.map((q) => q.id).toSet(), hasLength(2156));
    expect(catalog.map((q) => q.family).toSet(), {
      for (var i = 1; i <= 10; i++) ...['R$i', 'T$i'],
    });
    expect(catalog.where((q) => !q.isTranslated), hasLength(872));
  });

  test('durées et parties conformes à l’examen de l’ANFR', () {
    expect(examPartDefinitions['R']!.duration, const Duration(minutes: 15));
    expect(examPartDefinitions['T']!.duration, const Duration(minutes: 30));
    expect(examChoices.first.parts, ['R', 'T']);
  });

  for (final translated in [true, false]) {
    test('tirage : 2 questions par famille (traduites : $translated)', () {
      var translatedCount = 0;
      for (var seed = 0; seed < 50; seed++) {
        for (final choice in examChoices) {
          final parts = ExamBuilder(random: Random(seed))
              .build(catalog, choice, includeTranslated: translated);
          expect(parts.map((p) => p.definition.code), choice.parts);
          for (final part in parts) {
            final questions = part.questions.map((q) => q.question).toList();
            expect(questions.map((q) => q.id).toSet(), hasLength(20));
            for (var i = 1; i <= 10; i++) {
              final family = questions
                  .where((q) => q.family == '${part.definition.code}$i');
              expect(family, hasLength(2));
              expect(family.any((q) => !q.isTranslated), isTrue);
            }
            translatedCount += questions.where((q) => q.isTranslated).length;
          }
        }
      }
      expect(translatedCount, translated ? greaterThan(0) : 0);
    });
  }

  ExamPartResult result(String code, int score) =>
      ExamPartResult(definition: examPartDefinitions[code]!, questions: const [])
        ..score = score;

  test('il faut 10 à chaque épreuve, sans compensation', () {
    expect(evaluateExam([result('R', 10), result('T', 10)]),
        ExamOverallState.passed);
    expect(evaluateExam([result('R', 9), result('T', 20)]),
        ExamOverallState.failed);
    expect(
      evaluateExam([
        result('R', 20),
        ExamPartResult(definition: examPartDefinitions['T']!, questions: []),
      ]),
      ExamOverallState.incomplete,
    );
  });

  test('le texte partagé donne les deux notes', () {
    expect(examShareText(examChoices.first, [result('R', 12), result('T', 8)]),
        contains('Pas encore réussi'));
  });
}
