import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:hive_ce/hive.dart';

import 'package:fuenfzigohm/learning_state/answer_event.dart';
import 'package:fuenfzigohm/learning_state/learning_state_repository.dart';
import 'package:fuenfzigohm/learning_state/practice_question_selector.dart';
import 'package:fuenfzigohm/learning_state/reset_learning_state.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  late Directory hiveDirectory;
  late Box<dynamic> eventsBox;
  late Box<dynamic> settingsBox;
  late Box<dynamic> legacyProgressBox;

  setUpAll(() async {
    hiveDirectory = await Directory.systemTemp.createTemp('learning-state-');
    Hive.init(hiveDirectory.path);
    eventsBox = await Hive.openBox<dynamic>('events');
    settingsBox = await Hive.openBox<dynamic>('settings');
    legacyProgressBox = await Hive.openBox<dynamic>('legacy-progress');
  });

  setUp(() async {
    await eventsBox.clear();
    await settingsBox.clear();
    await legacyProgressBox.clear();
  });

  tearDownAll(() async {
    await Hive.close();
    await hiveDirectory.delete(recursive: true);
  });

  test('answer log projects scores by stable question id', () async {
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );

    await repository.recordAnswer(
      questionId: 'NA102',
      correct: true,
      selectedAnswerKey: 'a',
    );
    await repository.recordAnswer(
      questionId: 'NA102',
      correct: false,
      selectedAnswerKey: 'b',
    );

    expect(
      repository.answeredForQuestions(['NA101', 'NA102']),
      [false, true],
    );
    await repository.recordAnswer(
      questionId: 'NA102',
      correct: true,
      selectedAnswerKey: 'a',
    );

    expect(eventsBox.length, 3);
    expect(repository.scoreForQuestion('NA102'), 2);
    expect(repository.scoreForQuestion('EA111'), 0);

    final rebuiltRepository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );
    expect(rebuiltRepository.scoreForQuestion('NA102'), 2);

    final events =
        eventsBox.values.whereType<Map>().map(AnswerEvent.fromMap).toList();
    expect(events.where((event) => event.correct), hasLength(2));
    expect(events.where((event) => !event.correct), hasLength(1));
    expect(events.map((event) => event.deviceId).toSet(), hasLength(1));
  });

  test('a single answer is persisted before the lesson is completed', () async {
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );

    await repository.recordAnswer(
      questionId: 'NA102',
      correct: true,
      selectedAnswerKey: 'a',
    );

    await eventsBox.close();
    eventsBox = await Hive.openBox<dynamic>('events');

    final reopenedRepository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );
    expect(eventsBox, hasLength(1));
    expect(reopenedRepository.scoreForQuestion('NA102'), 1);
  });

  test('exam answers are stored in the same learning log with their source',
      () async {
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );

    await repository.recordAnswer(
      questionId: 'NA102',
      correct: false,
      selectedAnswerKey: 'b',
      source: 'exam',
    );

    expect(repository.hasAnsweredQuestion('NA102'), isTrue);
    final event = AnswerEvent.fromMap(eventsBox.values.single as Map);
    expect(event.source, 'exam');
    expect(event.correct, isFalse);
  });

  test('projection caps progress at learned threshold', () async {
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );

    for (int attempt = 0; attempt < 5; attempt++) {
      await repository.recordAnswer(
        questionId: 'NA102',
        correct: true,
        selectedAnswerKey: 'a',
      );
    }

    expect(repository.scoreForQuestion('NA102'), 5);
    expect(repository.progressForQuestions(['NA102']), 1);
  });

  test('practice includes wrongly answered questions as seen', () async {
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );
    await repository.recordAnswer(
      questionId: 'NA102',
      correct: false,
      selectedAnswerKey: 'b',
    );

    final selector = PracticeQuestionSelector();
    expect(
      selector.nextQuestionId(
        courseQuestionIds: ['NA101', 'NA102'],
        repository: repository,
      ),
      'NA102',
    );
  });

  test('practice prefers in-progress questions and repeats learned ones',
      () async {
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );
    await repository.recordAnswer(
      questionId: 'NA101',
      correct: true,
      selectedAnswerKey: 'a',
    );
    for (var attempt = 0; attempt < 3; attempt++) {
      await repository.recordAnswer(
        questionId: 'NA102',
        correct: true,
        selectedAnswerKey: 'a',
      );
    }

    final selector = PracticeQuestionSelector();
    final selections = List.generate(
      5,
      (_) => selector.nextQuestionId(
        courseQuestionIds: ['NA101', 'NA102', 'NA103'],
        repository: repository,
      ),
    );
    expect(selections.take(4), everyElement('NA101'));
    expect(selections.last, 'NA102');
  });

  test('practice continues with learned questions after work is complete',
      () async {
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );
    for (var attempt = 0; attempt < 3; attempt++) {
      await repository.recordAnswer(
        questionId: 'NA102',
        correct: true,
        selectedAnswerKey: 'a',
      );
    }

    final selector = PracticeQuestionSelector();
    expect(
      selector.nextQuestionId(
        courseQuestionIds: ['NA101', 'NA102'],
        repository: repository,
      ),
      'NA102',
    );
  });





  test('reset clears event and legacy learning state but keeps settings',
      () async {
    await settingsBox.put('Klasse', [1, 2, 3]);
    await settingsBox.put('learningStateMigrationV1', {'completed': true});
    await legacyProgressBox.put('[-1][0][0]', [3]);
    final repository = LearningStateRepository(
      eventsBox: eventsBox,
      settingsBox: settingsBox,
    );
    await repository.recordAnswer(
      questionId: 'NA102',
      correct: true,
      selectedAnswerKey: 'a',
    );
    expect(repository.scoreForQuestion('NA102'), 1);

    await resetLearningState(
      repository: repository,
      legacyProgressBox: legacyProgressBox,
    );

    expect(eventsBox, isEmpty);
    expect(legacyProgressBox, isEmpty);
    expect(repository.scoreForQuestion('NA102'), 0);
    expect(settingsBox.get('Klasse'), [1, 2, 3]);
    expect(settingsBox.get('learningStateMigrationV1'), {'completed': true});
  });
}
