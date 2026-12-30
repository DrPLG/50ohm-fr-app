import 'dart:convert';

import 'package:flutter/services.dart';

/// Leçon du cours, construite par tool/fr/construire_cours.py.
class Lesson {
  Lesson.fromJson(Map<String, dynamic> json)
      : id = json['id'] as String,
        title = json['titre'] as String,
        minutes = json['duree'] as int,
        objective = json['objectif'] as List,
        steps = [
          for (final step in json['etapes'] as List)
            LessonStep.fromJson(step as Map<String, dynamic>)
        ],
        keyPoints = (json['essentiel'] as List).cast<List>();

  final String id;
  final String title;
  final int minutes;
  final List objective;
  final List<LessonStep> steps;
  final List<List> keyPoints;

  /// Les étapes, puis la page « L'essentiel ».
  int get pageCount => steps.length + 1;
}

class LessonStep {
  LessonStep.fromJson(Map<String, dynamic> json)
      : title = json['titre'] as String,
        blocks = (json['blocs'] as List).cast<Map<String, dynamic>>();

  final String title;
  final List<Map<String, dynamic>> blocks;
}

class CourseChapter {
  CourseChapter.fromJson(Map<String, dynamic> json)
      : title = json['titre'] as String,
        icon = json['icone'] as String,
        lessons = [
          for (final lesson in json['lecons'] as List)
            Lesson.fromJson(lesson as Map<String, dynamic>)
        ];

  final String title;
  final String icon;
  final List<Lesson> lessons;
}

class Course {
  Course(this.chapters, this.questions);

  final List<CourseChapter> chapters;

  /// Questions du catalogue, par numéro.
  final Map<String, Map<String, dynamic>> questions;

  static Future<Course> load() async {
    final course = jsonDecode(
        await rootBundle.loadString('assets/cours/cours.json')) as Map;
    final catalog = jsonDecode(
            await rootBundle.loadString('assets/questions/Questions.json'))
        as Map<String, dynamic>;
    final questions = <String, Map<String, dynamic>>{};
    void collect(Map<String, dynamic> section) {
      for (final child in section['sections'] as List? ?? const []) {
        collect(child as Map<String, dynamic>);
      }
      for (final question in section['questions'] as List? ?? const []) {
        questions[question['number'].toString()] =
            question as Map<String, dynamic>;
      }
    }

    collect(catalog);
    return Course([
      for (final chapter in course['chapitres'] as List)
        CourseChapter.fromJson(chapter as Map<String, dynamic>)
    ], questions);
  }
}

/// Avancement dans le cours, gardé dans les réglages de l'application.
class CourseProgress {
  CourseProgress(this._box);

  final dynamic _box;

  int page(String lessonId) =>
      (_box.get('cours.$lessonId.page') as num?)?.toInt() ?? 0;

  bool isDone(String lessonId) => _box.get('cours.$lessonId.fini') == true;

  void setPage(String lessonId, int page) =>
      _box.put('cours.$lessonId.page', page);

  void setDone(String lessonId) {
    _box.put('cours.$lessonId.fini', true);
    _box.put('cours.$lessonId.page', 0);
  }
}
