import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:flutter_math_fork/flutter_math.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';
import 'package:package_info_plus/package_info_plus.dart';

import 'package:fuenfzigohm/constants.dart';
import 'package:fuenfzigohm/custom_libs/json.dart';
import 'package:fuenfzigohm/custom_libs/solution_index.dart';
import 'package:fuenfzigohm/exam/exam_simulation.dart';
import 'package:fuenfzigohm/repository/setting_repository.dart';
import 'package:fuenfzigohm/screens/aboutApp.dart';
import 'package:fuenfzigohm/screens/calculator_page.dart';
import 'package:fuenfzigohm/screens/chapterSelection.dart';
import 'package:fuenfzigohm/screens/exam_simulation.dart';
import 'package:fuenfzigohm/screens/practice.dart';
import 'package:fuenfzigohm/screens/question.dart';
import 'package:fuenfzigohm/screens/question_search.dart';
import 'package:fuenfzigohm/ui/welcome/bloc/welcome_bloc.dart';
import 'package:fuenfzigohm/ui/welcome/pages/welcome_layout.dart';
import 'package:fuenfzigohm/widgets/progress_overview_bar.dart';

class _MockSettingRepository extends Mock implements SettingRepository {}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();


  testWidgets('course selection returns to settings without losing setup',
      (tester) async {
    await tester.binding.setSurfaceSize(const Size(390, 844));
    addTearDown(() => tester.binding.setSurfaceSize(null));

    final repository = _MockSettingRepository();
    when(() => repository.courseClass).thenReturn({1});
    when(() => repository.setShowWelcomeScreen(any())).thenAnswer((_) async {});
    final bloc = WelcomeBloc(settingRepository: repository);
    addTearDown(bloc.close);

    await tester.pumpWidget(
      MaterialApp(
        initialRoute: '/course-selection',
        routes: {
          '/': (_) => const Scaffold(body: Text('Réglages')),
          '/course-selection': (_) => BlocProvider.value(
                value: bloc,
                child: const Scaffold(body: WelcomeCourseSelection()),
              ),
        },
      ),
    );

    await tester.scrollUntilVisible(find.text('Retour'), 500);
    await tester.tap(find.text('Retour'));
    await tester.pumpAndSettle();

    verify(() => repository.setShowWelcomeScreen(true)).called(1);
    expect(find.text('Réglages'), findsOneWidget);
  });

  testWidgets('welcome artwork keeps its blue accents in dark mode',
      (tester) async {
    final svg = await rootBundle.loadString('assets/welcome/Icons.svg');
    expect(svg, contains('stroke="#00A0E3"'));

    await tester.pumpWidget(
      MaterialApp(
        theme: ThemeData.dark(),
        home: const Scaffold(body: WelcomeGreeting()),
      ),
    );

    final artwork = tester.widget<SvgPicture>(find.byType(SvgPicture));
    expect(artwork.colorFilter, isNull);
  });

  testWidgets('practice intro explains the open-ended exercise',
      (tester) async {
    await tester.pumpWidget(
      const MaterialApp(home: PracticePage()),
    );

    expect(find.text('Séance de révision'), findsOneWidget);
    expect(find.textContaining('déjà traitées'), findsOneWidget);
    expect(find.textContaining('enregistrées aussitôt'), findsOneWidget);
    expect(find.text('Commencer'), findsOneWidget);
  });


  testWidgets('calculator only shows the scientific keypad', (tester) async {
    await tester.binding.setSurfaceSize(const Size(375, 812));
    addTearDown(() => tester.binding.setSurfaceSize(null));

    await tester.pumpWidget(
      const MaterialApp(home: CalculatorPage()),
    );

    Finder button(String label) =>
        find.byKey(ValueKey('calculator-button-$label'));
    Finder label(String label) =>
        find.byKey(ValueKey('calculator-label-$label'));

    expect(find.text('Calculatrice'), findsOneWidget);
    expect(find.text('sin'), findsNothing);
    expect(find.text('sqrt'), findsNothing);
    expect(label('sqrt'), findsOneWidget);
    expect(label('*'), findsOneWidget);
    expect(label('/'), findsOneWidget);
    expect(find.byType(Math), findsNWidgets(28));
    expect(
      tester.widget<MaterialButton>(button('xʸ')).color,
      tester.widget<MaterialButton>(button('sqrt')).color,
    );
    expect(
      tester.widget<MaterialButton>(button('e')).color,
      tester.widget<MaterialButton>(button('sqrt')).color,
    );
    expect(
      tester.widget<MaterialButton>(button('(')).color,
      tester.widget<MaterialButton>(button('+')).color,
    );
    expect(
      tester.widget<MaterialButton>(button(')')).color,
      tester.widget<MaterialButton>(button('-')).color,
    );
    expect(
      tester.getCenter(button('sin')).dy,
      lessThan(tester.getCenter(button('xʸ')).dy),
    );
    expect(find.byType(Drawer), findsNothing);
    expect(find.text('Calculator'), findsNothing);
    expect(find.text('Standard Calculator'), findsNothing);

    final seven = tester.getCenter(button('7'));
    final four = tester.getCenter(button('4'));
    final one = tester.getCenter(button('1'));
    expect(seven.dx, four.dx);
    expect(four.dx, one.dx);
    expect(seven.dy, lessThan(four.dy));
    expect(four.dy, lessThan(one.dy));
    expect(
      tester.getSize(button('=')).width,
      greaterThan(
        tester.getSize(button('0')).width * 1.8,
      ),
    );
    expect(
      tester.getSize(button('7')).height,
      greaterThanOrEqualTo(48),
    );

    expect(tester.getSize(button('sin')), tester.getSize(button('7')));
    expect(tester.getSize(button('⌫')), tester.getSize(button('7')));

    await tester.tap(button('sqrt'));
    await tester.pump();
    expect(find.text('sqrt('), findsOneWidget);
    await tester.tap(button('9'));
    await tester.tap(button('⌫'));
    await tester.pump();
    expect(find.text('sqrt('), findsOneWidget);
    await tester.tap(button('⌫'));
    await tester.pump();
    expect(find.text('0'), findsOneWidget);
    await tester.tap(button('sqrt'));
    await tester.tap(button('9'));
    await tester.tap(button(')'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('3.0'), findsOneWidget);
    await tester.tap(button('C'));
    await tester.tap(button('π'));
    await tester.tap(button('⌫'));
    await tester.pump();
    expect(find.text('0'), findsOneWidget);
    await tester.tap(button('3'));
    await tester.tap(button('x²'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('9.0'), findsOneWidget);
    await tester.tap(button('C'));

    await tester.tap(button('2'));
    await tester.tap(button('+'));
    await tester.tap(button('3'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('5.0'), findsOneWidget);

    await tester.tap(button('C'));
    await tester.tap(button('π'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('π'), findsOneWidget);

    await tester.tap(button('C'));
    await tester.tap(button('log₁₀'));
    await tester.tap(button('1'));
    await tester.tap(button('0'));
    await tester.tap(button('0'));
    await tester.tap(button(')'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('2.0'), findsOneWidget);

    await tester.tap(button('C'));
    await tester.tap(button('2'));
    await tester.tap(button('xʸ'));
    await tester.tap(button('3'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('8.0'), findsOneWidget);

    await tester.tap(button('C'));
    await tester.tap(button('sin'));
    await tester.tap(button('0'));
    await tester.tap(button(')'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('0.0'), findsOneWidget);

    await tester.tap(button('C'));
    await tester.tap(button('e'));
    await tester.tap(button('='));
    await tester.pump();
    expect(find.text('e'), findsOneWidget);
  });




  testWidgets('exam review uses training feedback and shows the solution',
      (tester) async {
    await SolutionIndex.load(
      loadAsset: (_) async => '{"AB101":[{"type":"texte","contenu":[{"t":"Loi d’Ohm"}]}]}',
    );
    final result = ExamQuestionResult(
      question: const ExamCatalogQuestion(
        id: 'AB101',
        part: 'T',
        family: 'T1',
        data: {
          'number': 'AB101',
          'origin': '50ohm',
          'question': 'Testfrage',
          'answer_a': 'Richtige Antwort',
          'answer_b': 'Falsche Antwort',
          'answer_c': 'Antwort C',
          'answer_d': 'Antwort D',
        },
      ),
      answerOrder: const [0, 1, 2, 3],
      selectedAnswer: 1,
    );

    await tester.pumpWidget(
      MaterialApp(home: ExamReviewPage(result: result)),
    );

    expect(find.text('Corrigé'), findsOneWidget);
    expect(find.text('Loi d’Ohm', findRichText: true), findsOneWidget);
    expect(find.text('AB101'), findsOneWidget);
    expect(find.text('Frage AB101'), findsNothing);
    expect(
      tester.widget<Icon>(find.byIcon(Icons.check_circle)).color,
      Colors.green.shade800,
    );
    expect(
      tester.widget<Icon>(find.byIcon(Icons.cancel)).color,
      Colors.red.shade800,
    );
    expect(
      tester
          .widgetList<Container>(find.byType(Container))
          .where((container) => container.color == correctFeedbackColor),
      hasLength(1),
    );
    expect(
      tester
          .widgetList<Container>(find.byType(Container))
          .where((container) => container.color == incorrectFeedbackColor),
      hasLength(1),
    );
  });

  testWidgets('wrongly answered questions count as in progress',
      (tester) async {
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: ProgressOverviewCard(
            questionScores: [0, 0, 1, 2, 3],
            answeredQuestions: [false, true, true, true, true],
          ),
        ),
      ),
    );

    expect(find.text('Acquises : 1'), findsOneWidget);
    expect(find.text('En cours : 3'), findsOneWidget);
    expect(find.text('À voir : 1'), findsOneWidget);
    expect(find.byTooltip(learningProgressExplanation), findsOneWidget);

    await tester.tap(find.text('Progression'));
    await tester.pump();
    expect(find.text(learningProgressExplanation), findsOneWidget);
  });

  testWidgets('long formulas wrap inside the available answer width',
      (tester) async {
    const availableWidth = 280.0;
    final formulaKey = GlobalKey();

    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: SizedBox(
            key: formulaKey,
            width: availableWidth,
            child: Text.rich(
              TextSpan(
                children: parseTextWithMath(
                  r'$P_{\textrm{ERP}} = (P_{\textrm{Sender}} - '
                  r'P_{\textrm{Verluste}}) \cdot G_{\textrm{Antenne}}$ '
                  'bezogen auf einen Halbwellendipol',
                  const TextStyle(fontSize: 22),
                ),
              ),
            ),
          ),
        ),
      ),
    );

    expect(find.byType(Math), findsAtLeastNWidgets(2));
    final availableRight = tester.getTopRight(find.byKey(formulaKey)).dx;
    for (final math in find.byType(Math).evaluate()) {
      expect(
        tester.getTopRight(find.byWidget(math.widget)).dx,
        lessThanOrEqualTo(availableRight + 0.01),
      );
    }
    expect(tester.takeException(), isNull);
  });

  test('lesson list maps all chapters without skipping or exceeding bounds',
      () {
    final json = Json({
      'sections': List.generate(14, (index) => {'title': 'Chapter $index'}),
    });
    final chapterCount = json.mainchaptersize() as int;
    final itemCount = lessonListItemCount(chapterCount);

    final chapterIndexes = [
      for (int itemIndex = lessonListHeaderItemCount;
          itemIndex < itemCount;
          itemIndex++)
        lessonChapterIndex(itemIndex),
    ];

    expect(itemCount, 16);
    expect(chapterIndexes, List.generate(14, (index) => index));
    expect(chapterIndexes.first, 0);
    expect(chapterIndexes.last, 13);
  });


  test('free learning overview merges all catalog parts of the course',
      () async {
    final rawCatalog =
        await rootBundle.loadString('assets/questions/Questions.json');
    final expectedQuestionIds = <String>{};

    for (final mainChapter in freeLearningMainChaptersForClasses({1})) {
      final catalog = jsonDecode(rawCatalog) as Map<String, dynamic>;
      final section =
          (catalog['sections'] as List)[mainChapter] as Map<String, dynamic>;
      filterQuestionSections(section, {1});
      expectedQuestionIds.addAll(Json(section).getAllQuestionIds(mainChapter));
    }

    final mergedQuestionIds = freeLearningOverviewQuestionIds(
      jsonDecode(rawCatalog) as Map<String, dynamic>,
      {1},
    );

    expect(mergedQuestionIds.toSet(), expectedQuestionIds);
    expect(mergedQuestionIds, hasLength(expectedQuestionIds.length));
  });


  test('question filter supports direct and nested question sections', () {
    final data = <String, dynamic>{
      'sections': [
        {
          'title': 'Direct',
          'questions': [
            {'class': '1'},
            {'class': '2'},
          ],
        },
        {
          'title': 'Nested',
          'sections': [
            {
              'title': 'Keep',
              'questions': [
                {'class': '1'},
              ],
            },
            {
              'title': 'Remove',
              'questions': [
                {'class': '2'},
              ],
            },
          ],
        },
        {
          'title': 'Remove direct',
          'questions': [
            {'class': '2'},
          ],
        },
      ],
    };

    filterQuestionSections(data, {1});

    final sections = data['sections'] as List;
    expect(sections, hasLength(2));
    expect((sections[0]['questions'] as List), hasLength(1));
    expect((sections[1]['sections'] as List), hasLength(1));
  });

  test('direct chapter questions are counted without fake subchapters', () {
    final json = Json({
      'sections': [
        {
          'title': 'Direct',
          'questions': [
            {'class': '1'},
            {'class': '1'},
          ],
        },
      ],
    });

    expect(json.chaptersize(0), 0);
    expect(json.chapterQuestionCount(0), 2);
    expect(json.getTotalQuestionCount(0), 2);
    expect(isDirectQuestionChapter(json, 0), isTrue);
    expect(lessonRowCount(json, 0), 1);
    expect(lessonRowTitle(json, 0, 0), 'Direct');
    expect(json.getAllQuestionKeys(1), [
      [1, 0, -1, 0],
      [1, 0, -1, 1],
    ]);
  });







  testWidgets('le choix du parcours propose les deux épreuves', (tester) async {
    await tester.binding.setSurfaceSize(const Size(360, 740));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final repository = _MockSettingRepository();
    when(() => repository.courseClass).thenReturn({});
    when(() => repository.setCourseClass(any())).thenAnswer((_) async {});
    when(() => repository.setShowWelcomeScreen(any())).thenAnswer((_) async {});
    final bloc = WelcomeBloc(settingRepository: repository);
    addTearDown(bloc.close);
    await tester.pumpWidget(MaterialApp(
      home: BlocProvider.value(
          value: bloc, child: const WelcomeCourseSelection()),
    ));
    expect(find.text('Examen complet'), findsOneWidget);
    expect(find.text('Réglementation seule'), findsOneWidget);
    await tester.ensureVisible(find.text('Technique seule'));
    await tester.tap(find.text('Technique seule'));
    await tester.pump();
    verify(() => repository.setCourseClass({2})).called(1);
  });

  testWidgets('la page À propos crédite le DARC et la traduction',
      (tester) async {
    PackageInfo.setMockInitialValues(
      appName: appName,
      packageName: 'fr.test',
      version: '0.2.0',
      buildNumber: '2',
      buildSignature: '',
    );
    await tester.binding.setSurfaceSize(const Size(390, 1600));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    await tester.pumpWidget(const MaterialApp(home: AboutAppPage()));
    await tester.pumpAndSettle();
    expect(find.textContaining('Konrad Gralher'), findsOneWidget);
    expect(find.textContaining('GPL version 3'), findsOneWidget);
    expect(find.textContaining('F4JWI'), findsOneWidget);
  });

  test('la vue par épreuve suit le parcours choisi', () {
    expect(freeLearningMainChaptersForClasses({1, 2}), [0, 1]);
    expect(freeLearningMainChaptersForClasses({}), [0, 1]);
    expect(freeLearningMainChaptersForClasses({1}), [0]);
    expect(freeLearningMainChaptersForClasses({2}), [1]);
    expect(freeLearningSwipeHintForClasses({1, 2}, 0), contains('technique'));
    expect(freeLearningSwipeHintForClasses({1}, 0), isNull);
  });

  test('la recherche trouve les numéros, puis les mots sans accents', () async {
    final raw = await rootBundle.loadString('assets/questions/Questions.json');
    final questions = buildQuestionSearchIndex(jsonDecode(raw));
    expect(questions, hasLength(2156));
    expect(searchQuestions(questions, 't5 003').first.questionId, 'T5-003');
    expect(searchQuestions(questions, 'ab101').single.questionId, 'AB101');
    final found = searchQuestions(questions, 'resistance');
    expect(found, isNotEmpty);
    expect(found.every((q) => q.searchText.contains('resistance')), isTrue);
    expect(searchQuestions(questions, 'zzzzz'), isEmpty);
  });
}
