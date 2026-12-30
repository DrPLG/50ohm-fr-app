import 'package:flutter/material.dart';

/// Les deux épreuves de l'examen français. Le champ « class » des questions
/// vaut 1 pour la réglementation et 2 pour la technique.
class CourseClass {
  static const REGULATION_COLOR = Color(0xFF1B75BC);
  static const TECHNIQUE_COLOR = Color(0xFFB8453B);
  static const COMPLETE_COLOR = Color(0xFF23805A);

  static const CLASS_REGULATION = 1;
  static const CLASS_TECHNIQUE = 2;

  static const COURSE_REGULATION = {CLASS_REGULATION};
  static const COURSE_TECHNIQUE = {CLASS_TECHNIQUE};
  static const COURSE_COMPLETE = {CLASS_REGULATION, CLASS_TECHNIQUE};

  /// Parcours correspondant aux épreuves choisies (complet par défaut).
  static String getCourseResourcePath(Set<int> course) =>
      'assets/questions/${courseId(course)}.json';

  static String courseId(Iterable<int> course) {
    final regulation = course.contains(CLASS_REGULATION);
    final technique = course.contains(CLASS_TECHNIQUE);
    if (regulation && !technique) return 'R';
    if (technique && !regulation) return 'T';
    return 'RT';
  }

  /// Épreuves enregistrées dans les réglages.
  static Set<int> read(Object? stored) =>
      stored is Iterable ? stored.whereType<num>().map((v) => v.toInt()).toSet() : {};
}
