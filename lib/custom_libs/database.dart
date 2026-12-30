import 'package:flutter/material.dart';
import 'package:hive_ce_flutter/hive_flutter.dart';

import 'package:fuenfzigohm/learning_state/learning_state_repository.dart';
import 'package:fuenfzigohm/custom_libs/solution_index.dart';

class Database {
  var progress;
  var settings;
  var bookmarks;

  load() async {
    await SolutionIndex.load();
    await Hive.initFlutter();
    settings = await Hive.openBox('settings');
    progress = await Hive.openBox('progress');
    bookmarks = await Hive.openBox('bookmarks');
    final learningEvents = await Hive.openBox('learning_events_v1');
    final learningStateRepository = LearningStateRepository(
      eventsBox: learningEvents,
      settingsBox: settings,
    );
    return [progress, settings, learningStateRepository, bookmarks];
  }
}

class DatabaseWidget extends InheritedWidget {
  final Box settings_database;
  final Box prog_database;
  final LearningStateRepository learningStateRepository;
  final Box bookmarks_database;

  const DatabaseWidget({
    required this.settings_database,
    required this.prog_database,
    required this.learningStateRepository,
    required this.bookmarks_database,
    required Widget child,
  }) : super(child: child);

  @override
  bool updateShouldNotify(covariant InheritedWidget oldWidget) => false;

  static DatabaseWidget? maybeOf(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<DatabaseWidget>();

  static DatabaseWidget of(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<DatabaseWidget>()!;
}
