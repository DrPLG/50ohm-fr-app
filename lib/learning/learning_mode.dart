import 'package:hive_ce/hive.dart';

enum LearningMode {
  course('Par famille',
      'Choisir une famille de l’examen, puis une leçon.'),
  continuous('En continu',
      'Suivre toutes les leçons dans l’ordre, avec des révisions mêlées.'),
  catalog('Par épreuve',
      'Réglementation et technique sur deux pages séparées.');

  const LearningMode(this.label, this.description);

  final String label;
  final String description;

  static LearningMode read(Box settings) {
    final stored = settings.get('learningMode');
    for (final mode in values) {
      if (mode.name == stored) return mode;
    }
    return settings.get('courseOrdering', defaultValue: true) == false
        ? catalog
        : course;
  }

  Future<void> save(Box settings) async {
    await settings.put('learningMode', name);
    await settings.put('courseOrdering', this != catalog);
  }
}
