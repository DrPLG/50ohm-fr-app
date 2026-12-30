import 'dart:math';

import 'package:flutter/material.dart';

import 'package:fuenfzigohm/repository/models/course_class.dart';

/// Format de l'examen ANFR : 20 questions par épreuve, 2 par famille,
/// 1 point par bonne réponse, et au moins 10 sur 20 à chaque épreuve.
const examQuestionCount = 20;
const examPassingScore = 10;
const examQuestionsPerFamily = 2;

/// Réglage : tirer aussi des questions traduites de 50ohm (vrai par défaut).
const examTranslatedSettingsKey = 'examTranslated';

class ExamPartDefinition {
  final String code;
  final String label;
  final Duration duration;

  const ExamPartDefinition(this.code, this.label, this.duration);
}

const examPartDefinitions = <String, ExamPartDefinition>{
  'R': ExamPartDefinition('R', 'Réglementation', Duration(minutes: 15)),
  'T': ExamPartDefinition('T', 'Technique', Duration(minutes: 30)),
};

class ExamChoice {
  final String id;
  final String label;
  final String detail;
  final List<String> parts;
  final Color color;

  const ExamChoice({
    required this.id,
    required this.label,
    required this.detail,
    required this.parts,
    required this.color,
  });
}

const examChoices = <ExamChoice>[
  ExamChoice(
    id: 'RT',
    label: 'Examen complet',
    detail: 'Réglementation puis technique · 45 min',
    parts: ['R', 'T'],
    color: CourseClass.COMPLETE_COLOR,
  ),
  ExamChoice(
    id: 'R',
    label: 'Réglementation',
    detail: '20 questions · 15 min',
    parts: ['R'],
    color: CourseClass.REGULATION_COLOR,
  ),
  ExamChoice(
    id: 'T',
    label: 'Technique',
    detail: '20 questions · 30 min',
    parts: ['T'],
    color: CourseClass.TECHNIQUE_COLOR,
  ),
];

class ExamCatalogQuestion {
  final String id;
  final String part;
  final String family;
  final Map<String, dynamic> data;

  const ExamCatalogQuestion({
    required this.id,
    required this.part,
    required this.family,
    required this.data,
  });

  bool get isTranslated => data['origin'] == '50ohm';
}

List<ExamCatalogQuestion> buildExamCatalog(Map<String, dynamic> catalog) {
  final result = <ExamCatalogQuestion>[];
  const parts = ['R', 'T'];
  final sections = catalog['sections'] as List;
  for (var index = 0; index < parts.length; index++) {
    for (final family in sections[index]['sections'] as List) {
      for (final lesson in family['sections'] as List) {
        for (final question in lesson['questions'] as List) {
          result.add(ExamCatalogQuestion(
            id: question['number'].toString(),
            part: parts[index],
            family: family['family'].toString(),
            data: (question as Map).cast<String, dynamic>(),
          ));
        }
      }
    }
  }
  return result;
}

class ExamQuestionResult {
  final ExamCatalogQuestion question;
  final List<int> answerOrder;
  int? selectedAnswer;

  ExamQuestionResult({
    required this.question,
    required this.answerOrder,
    this.selectedAnswer,
  });

  bool get answered => selectedAnswer != null;
  bool get correct => selectedAnswer == 0;
}

class ExamPartResult {
  final ExamPartDefinition definition;
  final List<ExamQuestionResult> questions;
  int? score;
  bool timedOut = false;

  ExamPartResult({required this.definition, required this.questions});

  int evaluate() =>
      score = questions.where((question) => question.correct).length;
}

enum ExamOverallState { incomplete, passed, failed }

ExamOverallState evaluateExam(List<ExamPartResult> parts) {
  if (parts.any((part) => part.score == null)) {
    return ExamOverallState.incomplete;
  }
  return parts.every((part) => part.score! >= examPassingScore)
      ? ExamOverallState.passed
      : ExamOverallState.failed;
}

class ExamBuilder {
  final Random random;

  ExamBuilder({Random? random}) : random = random ?? Random();

  List<ExamPartResult> build(
    List<ExamCatalogQuestion> catalog,
    ExamChoice choice, {
    bool includeTranslated = true,
  }) {
    return choice.parts.map((partCode) {
      final families = <String, List<ExamCatalogQuestion>>{};
      for (final question in catalog.where((q) => q.part == partCode)) {
        families.putIfAbsent(question.family, () => []).add(question);
      }
      final picked = [
        for (final family in families.values)
          ...pickFromFamily(family, includeTranslated, random),
      ]..shuffle(random);
      return ExamPartResult(
        definition: examPartDefinitions[partCode]!,
        questions: picked.map((question) {
          final order = [0, 1, 2, 3]..shuffle(random);
          return ExamQuestionResult(question: question, answerOrder: order);
        }).toList(),
      );
    }).toList();
  }
}

/// Deux questions par famille, dont au moins une question française.
List<ExamCatalogQuestion> pickFromFamily(
  List<ExamCatalogQuestion> family,
  bool includeTranslated,
  Random random,
) {
  final french = family.where((q) => !q.isTranslated).toList()..shuffle(random);
  final first = french.first;
  final others = (includeTranslated ? family : french)
      .where((q) => q.id != first.id)
      .toList()
    ..shuffle(random);
  return [first, ...others.take(examQuestionsPerFamily - 1)];
}

String examShareText(ExamChoice choice, List<ExamPartResult> parts) {
  final scores = parts
      .map((part) =>
          '${part.definition.label} ${part.score}/${part.questions.length}')
      .join(', ');
  final passed = evaluateExam(parts) == ExamOverallState.passed;
  return 'Mon examen blanc radioamateur : $scores. '
      '${passed ? 'Réussi !' : 'Pas encore réussi.'}';
}
