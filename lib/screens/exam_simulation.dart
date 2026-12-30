import 'dart:async';
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:share_plus/share_plus.dart';

import 'package:fuenfzigohm/constants.dart';
import 'package:fuenfzigohm/custom_libs/database.dart';
import 'package:fuenfzigohm/custom_libs/solution_index.dart';
import 'package:fuenfzigohm/custom_libs/url_launcher.dart';
import 'package:fuenfzigohm/exam/exam_simulation.dart';
import 'package:fuenfzigohm/screens/question.dart';
import 'package:fuenfzigohm/style/style.dart';
import 'package:fuenfzigohm/widgets/explanation_card.dart';
import 'package:fuenfzigohm/widgets/question_figure.dart';

class ExamSimulationPage extends StatefulWidget {
  final List<ExamCatalogQuestion>? initialCatalog;

  const ExamSimulationPage({super.key, this.initialCatalog});

  @override
  State<ExamSimulationPage> createState() => _ExamSimulationPageState();
}

class _ExamSimulationPageState extends State<ExamSimulationPage> {
  List<ExamCatalogQuestion>? _catalog;
  String? _error;

  @override
  void initState() {
    super.initState();
    if (widget.initialCatalog != null) {
      _catalog = widget.initialCatalog;
    } else {
      _loadCatalog();
    }
  }

  Future<void> _loadCatalog() async {
    try {
      final raw =
          await rootBundle.loadString('assets/questions/Questions.json');
      final catalog = buildExamCatalog(
        jsonDecode(raw) as Map<String, dynamic>,
      );
      if (!mounted) return;
      setState(() => _catalog = catalog);
    } catch (error) {
      if (!mounted) return;
      setState(() => _error = 'Les questions n’ont pas pu être chargées.');
      debugPrint('Could not load exam catalog: $error');
    }
  }

  void _startExam(ExamChoice choice) {
    final catalog = _catalog;
    if (catalog == null) return;
    try {
      final parts = ExamBuilder().build(
        catalog,
        choice,
        includeTranslated: DatabaseWidget.of(context)
                .settings_database
                .get(examTranslatedSettingsKey) !=
            false,
      );
      Navigator.of(context).push(
        MaterialPageRoute(
          builder: (_) => ExamSessionPage(choice: choice, parts: parts),
        ),
      );
    } catch (error) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
            content: Text('L’examen blanc n’a pas pu être préparé.')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Examen blanc')),
      body: SafeArea(
        child: _error != null
            ? Center(child: Text(_error!))
            : _catalog == null
                ? const Center(child: CircularProgressIndicator())
                : SingleChildScrollView(
                    padding: const EdgeInsets.all(20),
                    child: Center(
                      child: ConstrainedBox(
                        constraints: const BoxConstraints(maxWidth: 850),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.stretch,
                          children: [
                            Text(
                              'Examen blanc',
                              style: Theme.of(context)
                                  .textTheme
                                  .displaySmall
                                  ?.copyWith(fontWeight: FontWeight.bold),
                            ),
                            const SizedBox(height: 8),
                            Text(
                              'Quelle épreuve voulez-vous passer ?',
                              style: Theme.of(context).textTheme.titleLarge,
                            ),
                            const SizedBox(height: 28),
                            _ExamChoices(onSelected: _startExam),
                            const SizedBox(height: 28),
                            Card(
                              child: const Padding(
                                padding: EdgeInsets.all(18),
                                child: Text(
                                  'Comme à l’ANFR : 20 questions par épreuve, '
                                  'deux par famille du programme, un point par '
                                  'bonne réponse. Il faut au moins 10 sur 20 à '
                                  'chaque épreuve.',
                                ),
                              ),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ),
      ),
    );
  }

}

class _ExamChoices extends StatelessWidget {
  final ValueChanged<ExamChoice> onSelected;

  const _ExamChoices({required this.onSelected});

  @override
  Widget build(BuildContext context) {
    final textTheme = Theme.of(context).textTheme;
    return LayoutBuilder(builder: (context, constraints) {
      final columns = constraints.maxWidth >= 600 ? 3 : 1;
      final width = (constraints.maxWidth - (columns - 1) * 12) / columns;
      return Wrap(
        spacing: 12,
        runSpacing: 12,
        children: [
          for (final choice in examChoices)
            SizedBox(
              width: width,
              child: TextButton(
                style: TextButton.styleFrom(
                  foregroundColor: Colors.white,
                  backgroundColor: choice.color,
                  padding:
                      const EdgeInsets.symmetric(horizontal: 12, vertical: 20),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(10),
                  ),
                ),
                onPressed: () => onSelected(choice),
                child: Column(
                  children: [
                    Text(choice.label,
                        textAlign: TextAlign.center,
                        style: textTheme.titleLarge
                            ?.copyWith(color: Colors.white)),
                    const SizedBox(height: 5),
                    Text(choice.detail,
                        textAlign: TextAlign.center,
                        style: textTheme.bodyMedium
                            ?.copyWith(color: Colors.white)),
                  ],
                ),
              ),
            ),
        ],
      );
    });
  }
}

class ExamSessionPage extends StatefulWidget {
  final ExamChoice choice;
  final List<ExamPartResult> parts;

  const ExamSessionPage({
    super.key,
    required this.choice,
    required this.parts,
  });

  @override
  State<ExamSessionPage> createState() => _ExamSessionPageState();
}

class _ExamSessionPageState extends State<ExamSessionPage> {
  int _partIndex = 0;
  int _questionIndex = 0;
  int? _selectedAnswer;
  late DateTime _deadline;
  Timer? _timer;
  int _remainingSeconds = 0;
  bool _transitioning = false;
  bool _paused = false;

  ExamPartResult get _part => widget.parts[_partIndex];
  ExamQuestionResult get _question => _part.questions[_questionIndex];

  @override
  void initState() {
    super.initState();
    _startPartTimer();
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  void _startPartTimer() {
    _timer?.cancel();
    _deadline = DateTime.now().add(_part.definition.duration);
    _remainingSeconds = _part.definition.duration.inSeconds;
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (!mounted || _transitioning || _paused) return;
      final remaining = _deadline.difference(DateTime.now()).inSeconds;
      if (remaining <= 0) {
        setState(() => _remainingSeconds = 0);
        _finishPart(timedOut: true);
      } else {
        setState(() => _remainingSeconds = remaining);
      }
    });
  }

  void _toggleTimer() {
    if (_transitioning) return;
    setState(() {
      if (_paused) {
        _deadline = DateTime.now().add(Duration(seconds: _remainingSeconds));
      }
      _paused = !_paused;
    });
  }

  Future<void> _continue() async {
    if (_selectedAnswer == null || _transitioning) return;
    await _recordCurrentAnswer();
    if (!mounted) return;
    if (_questionIndex < _part.questions.length - 1) {
      setState(() {
        _questionIndex++;
        _selectedAnswer = _part.questions[_questionIndex].selectedAnswer;
      });
      return;
    }
    await _finishPart(timedOut: false);
  }

  Future<void> _recordCurrentAnswer() async {
    final selected = _selectedAnswer;
    if (selected == null || _question.selectedAnswer != null) return;
    _question.selectedAnswer = selected;
    await DatabaseWidget.of(context).learningStateRepository.recordAnswer(
          questionId: _question.question.id,
          correct: selected == 0,
          selectedAnswerKey: const ['a', 'b', 'c', 'd'][selected],
          source: 'exam',
        );
  }

  Future<void> _finishPart({required bool timedOut}) async {
    if (_transitioning) return;
    _transitioning = true;
    _timer?.cancel();
    if (_selectedAnswer != null) await _recordCurrentAnswer();
    _part.timedOut = timedOut;
    _part.evaluate();
    if (!mounted) return;

    if (_partIndex == widget.parts.length - 1) {
      Navigator.of(context).pushReplacement(
        MaterialPageRoute(
          builder: (_) => ExamResultPage(
            choice: widget.choice,
            parts: widget.parts,
          ),
        ),
      );
      return;
    }

    await showDialog<void>(
      context: context,
      barrierDismissible: false,
      builder: (dialogContext) => AlertDialog(
        title: Text(
          timedOut ? 'Le temps est écoulé' : 'Épreuve terminée',
        ),
        content: Text(
          'Épreuve suivante : '
          '${widget.parts[_partIndex + 1].definition.label.toLowerCase()}. '
          'Vous verrez vos résultats à la fin de l’examen.',
        ),
        actions: [
          FilledButton(
            onPressed: () => Navigator.of(dialogContext).pop(),
            child: const Text('Commencer l’épreuve suivante'),
          ),
        ],
      ),
    );
    if (!mounted) return;
    setState(() {
      _partIndex++;
      _questionIndex = 0;
      _selectedAnswer = null;
      _transitioning = false;
      _paused = false;
    });
    _startPartTimer();
  }

  Future<bool> _confirmAbort() async {
    if (_transitioning) return false;
    final abort = await showDialog<bool>(
      context: context,
      builder: (dialogContext) => AlertDialog(
        title: const Text('Arrêter l’examen ?'),
        content: const Text(
          'Les réponses déjà données restent comptées dans votre progression.',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(dialogContext).pop(false),
            child: const Text('Continuer'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(dialogContext).pop(true),
            child: const Text('Arrêter'),
          ),
        ],
      ),
    );
    if (abort == true) {
      await _recordCurrentAnswer();
      return true;
    }
    return false;
  }

  String get _formattedTime {
    final minutes = _remainingSeconds ~/ 60;
    final seconds = _remainingSeconds % 60;
    return '${minutes.toString().padLeft(2, '0')}:'
        '${seconds.toString().padLeft(2, '0')}';
  }

  @override
  Widget build(BuildContext context) {
    return PopScope(
      canPop: false,
      onPopInvoked: (didPop) async {
        if (didPop || !await _confirmAbort() || !context.mounted) return;
        Navigator.of(context).pop();
      },
      child: Scaffold(
        appBar: AppBar(
          title: Text(widget.choice.label),
          actions: [
            Semantics(
              button: true,
              label: _paused
                  ? 'Reprendre, temps restant : $_formattedTime'
                  : 'Mettre en pause, temps restant : $_formattedTime',
              child: TextButton.icon(
                onPressed: _toggleTimer,
                icon: Icon(_paused ? Icons.play_arrow : Icons.pause),
                label: Text(
                  _formattedTime,
                  style: TextStyle(
                    color: _remainingSeconds <= 300
                        ? Theme.of(context).colorScheme.error
                        : null,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
            ),
          ],
        ),
        body: SafeArea(
          child: Column(
            children: [
              LinearProgressIndicator(
                value: (_questionIndex + 1) / _part.questions.length,
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 12, 20, 4),
                child: Row(
                  children: [
                    Expanded(
                      child: Text(
                        _part.definition.label,
                        style: Theme.of(context).textTheme.titleMedium,
                      ),
                    ),
                    Text(
                      '${_questionIndex + 1}/${_part.questions.length}',
                      style: Theme.of(context).textTheme.labelLarge,
                    ),
                  ],
                ),
              ),
              Expanded(
                child: Stack(
                  children: [
                    ExamQuestionCard(
                      key: ValueKey(_question.question.id),
                      question: _question,
                      selectedAnswer: _selectedAnswer,
                      onSelected: _paused
                          ? null
                          : (answer) {
                              setState(() => _selectedAnswer = answer);
                            },
                    ),
                    if (_paused)
                      Positioned.fill(
                        child: ColoredBox(
                          color: Theme.of(context)
                              .scaffoldBackgroundColor
                              .withOpacity(0.92),
                          child: const Center(
                            child: Column(
                              mainAxisSize: MainAxisSize.min,
                              children: [
                                Icon(Icons.pause_circle_outline, size: 64),
                                SizedBox(height: 12),
                                Text(
                                  'En pause',
                                  style: TextStyle(
                                    fontSize: 24,
                                    fontWeight: FontWeight.bold,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ),
                      ),
                  ],
                ),
              ),
              SafeArea(
                top: false,
                child: Padding(
                  padding: const EdgeInsets.all(12),
                  child: SizedBox(
                    width: double.infinity,
                    child: ElevatedButton(
                      style: buttonstyle(main_col),
                      onPressed:
                          _selectedAnswer == null || _transitioning || _paused
                              ? null
                              : _continue,
                      child: Text(
                        _questionIndex == _part.questions.length - 1
                            ? 'Terminer l’épreuve'
                            : 'Suivant',
                        style: const TextStyle(color: Colors.black),
                      ),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class ExamQuestionCard extends StatelessWidget {
  final ExamQuestionResult question;
  final int? selectedAnswer;
  final ValueChanged<int>? onSelected;
  final bool revealResult;

  const ExamQuestionCard({
    super.key,
    required this.question,
    required this.selectedAnswer,
    this.onSelected,
    this.revealResult = false,
  });

  @override
  Widget build(BuildContext context) {
    final data = question.question.data;
    return ListView(
      padding: const EdgeInsets.only(top: 12, bottom: 40),
      children: [
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 20),
          child: Text.rich(
            TextSpan(
              children: parseTextWithMath(
                data['question']?.toString() ?? '',
                Theme.of(context).textTheme.titleLarge ?? const TextStyle(),
              ),
            ),
          ),
        ),
        if (data['picture_question'] != null) ...[
          const SizedBox(height: 16),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 20),
            child: QuestionFigure(
              id: data['picture_question'].toString(),
              naturalWidth: data['picture_width'] as double?,
              label: data['picture_label']?.toString() ?? 'Schéma',
            ),
          ),
        ],
        const Divider(height: 32),
        for (var displayIndex = 0;
            displayIndex < question.answerOrder.length;
            displayIndex++)
          _ExamAnswerTile(
            data: data,
            sourceIndex: question.answerOrder[displayIndex],
            selected: selectedAnswer == question.answerOrder[displayIndex],
            revealResult: revealResult,
            onTap: onSelected == null
                ? null
                : () => onSelected!(question.answerOrder[displayIndex]),
          ),
        if (revealResult) ...[
          Padding(
            padding: const EdgeInsets.fromLTRB(20, 16, 20, 0),
            child: Text(questionOrigin(data),
                style: Theme.of(context).textTheme.bodySmall),
          ),
          if (ExplanationCard.hasContent(data)) ExplanationCard(question: data),
        ],
      ],
    );
  }
}

class _ExamAnswerTile extends StatelessWidget {
  final Map<String, dynamic> data;
  final int sourceIndex;
  final bool selected;
  final bool revealResult;
  final VoidCallback? onTap;

  const _ExamAnswerTile({
    required this.data,
    required this.sourceIndex,
    required this.selected,
    required this.revealResult,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    const keys = ['a', 'b', 'c', 'd'];
    final key = keys[sourceIndex];
    final isCorrect = sourceIndex == 0;
    final background = revealResult
        ? isCorrect
            ? correctFeedbackColor
            : selected
                ? incorrectFeedbackColor
                : Colors.transparent
        : Colors.transparent;
    final text = data['answer_$key']?.toString();
    final picture = data['picture_$key']?.toString();

    return Container(
      color: background,
      child: RadioListTile<int>(
        value: sourceIndex,
        groupValue: selected ? sourceIndex : null,
        onChanged: onTap == null ? null : (_) => onTap!(),
        fillColor: MaterialStateColor.resolveWith((states) => main_col),
        activeColor: main_col,
        secondary: revealResult && (isCorrect || selected)
            ? Icon(
                isCorrect ? Icons.check_circle : Icons.cancel,
                color: isCorrect ? Colors.green.shade800 : Colors.red.shade800,
              )
            : null,
        title: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            if (text != null && text.isNotEmpty)
              Text.rich(
                TextSpan(
                  children: parseTextWithMath(
                    text,
                    Theme.of(context).textTheme.titleMedium?.copyWith(
                              color: revealResult && (isCorrect || selected)
                                  ? Colors.black87
                                  : null,
                            ) ??
                        const TextStyle(),
                  ),
                ),
              ),
            if (picture != null && picture.isNotEmpty)
              QuestionFigure(
                id: picture,
                useDarkForeground: revealResult && (isCorrect || selected),
              ),
          ],
        ),
      ),
    );
  }
}

class ExamResultPage extends StatelessWidget {
  final ExamChoice choice;
  final List<ExamPartResult> parts;

  const ExamResultPage({
    super.key,
    required this.choice,
    required this.parts,
  });

  @override
  Widget build(BuildContext context) {
    final state = evaluateExam(parts);
    return Scaffold(
      appBar: AppBar(title: const Text('Résultat')),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 760),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Icon(
                    _resultIcon(state),
                    size: 72,
                    color: _resultColor(context, state),
                  ),
                  const SizedBox(height: 16),
                  Text(
                    _resultTitle(state),
                    textAlign: TextAlign.center,
                    style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                          fontWeight: FontWeight.bold,
                        ),
                  ),
                  const SizedBox(height: 8),
                  Text(
                    _resultDescription(state),
                    textAlign: TextAlign.center,
                    style: Theme.of(context).textTheme.titleMedium,
                  ),
                  const SizedBox(height: 24),
                  FilledButton.icon(
                    onPressed: () => _share(context),
                    icon: const Icon(Icons.share),
                    label: const Text('Partager le résultat'),
                  ),
                  const SizedBox(height: 28),
                  for (var partIndex = 0;
                      partIndex < parts.length;
                      partIndex++) ...[
                    _PartResultCard(part: parts[partIndex]),
                    const SizedBox(height: 16),
                  ],
                  OutlinedButton(
                    onPressed: () => Navigator.of(context).pop(),
                    child: const Text('Nouvel examen blanc'),
                  ),
                  const SizedBox(height: 24),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  Future<void> _share(BuildContext context) async {
    final box = context.findRenderObject() as RenderBox?;
    await Share.share(
      examShareText(choice, parts),
      subject: 'Examen blanc radioamateur',
      sharePositionOrigin:
          box == null ? null : box.localToGlobal(Offset.zero) & box.size,
    );
  }

  static IconData _resultIcon(ExamOverallState state) => switch (state) {
        ExamOverallState.passed => Icons.verified,
        ExamOverallState.failed => Icons.cancel,
        ExamOverallState.incomplete => Icons.stop_circle,
      };

  static Color _resultColor(BuildContext context, ExamOverallState state) =>
      state == ExamOverallState.passed
          ? Colors.green
          : Theme.of(context).colorScheme.error;

  String _resultTitle(ExamOverallState state) => switch (state) {
        ExamOverallState.passed =>
          parts.length == 1 ? 'Épreuve réussie' : 'Examen réussi',
        ExamOverallState.failed =>
          parts.length == 1 ? 'Épreuve non réussie' : 'Examen non réussi',
        ExamOverallState.incomplete => 'Examen interrompu',
      };

  String _resultDescription(ExamOverallState state) => switch (state) {
        ExamOverallState.passed => parts.length == 1
            ? 'Vous avez au moins 10 points sur 20.'
            : 'Vous avez au moins 10 points sur 20 à chaque épreuve.',
        ExamOverallState.failed => parts.length == 1
            ? 'Il faut au moins 10 points sur 20.'
            : 'Il faut au moins 10 points sur 20 à chaque épreuve. Une '
                'épreuve réussie ne compense pas l’autre.',
        ExamOverallState.incomplete =>
          'Toutes les épreuves n’ont pas été terminées.',
      };
}

class _PartResultCard extends StatelessWidget {
  final ExamPartResult part;

  const _PartResultCard({required this.part});

  @override
  Widget build(BuildContext context) {
    final score = part.score ?? 0;
    final color = score >= examPassingScore
        ? Colors.green
        : Theme.of(context).colorScheme.error;
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(18),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              children: [
                Expanded(
                  child: Text(
                    part.definition.label,
                    style: Theme.of(context).textTheme.titleMedium?.copyWith(
                          fontWeight: FontWeight.bold,
                        ),
                  ),
                ),
                Text(
                  '$score/${part.questions.length}',
                  style: Theme.of(context).textTheme.titleLarge?.copyWith(
                        color: color,
                        fontWeight: FontWeight.bold,
                      ),
                ),
              ],
            ),
            const SizedBox(height: 14),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                for (var index = 0; index < part.questions.length; index++)
                  _QuestionResultButton(
                    number: index + 1,
                    result: part.questions[index],
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

class _QuestionResultButton extends StatelessWidget {
  final int number;
  final ExamQuestionResult result;

  const _QuestionResultButton({required this.number, required this.result});

  @override
  Widget build(BuildContext context) {
    final color = !result.answered
        ? Colors.grey
        : result.correct
            ? Colors.green
            : Theme.of(context).colorScheme.error;
    return Tooltip(
      message: !result.answered
          ? 'Sans réponse'
          : result.correct
              ? 'Bonne réponse'
              : 'Mauvaise réponse : ouvrir la correction',
      child: InkWell(
        borderRadius: BorderRadius.circular(8),
        onTap: () => Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => ExamReviewPage(result: result),
                  ),
                ),
        child: Container(
          width: 44,
          height: 44,
          alignment: Alignment.center,
          decoration: BoxDecoration(
            color: color,
            borderRadius: BorderRadius.circular(8),
          ),
          child: Text(
            '$number',
            style: const TextStyle(
              color: Colors.white,
              fontWeight: FontWeight.bold,
            ),
          ),
        ),
      ),
    );
  }
}

class ExamReviewPage extends StatelessWidget {
  final ExamQuestionResult result;

  const ExamReviewPage({super.key, required this.result});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(result.question.id),
        actions: [
          if (SolutionIndex.hasSolution(result.question.id))
            IconButton(
              icon: const Icon(Icons.lightbulb, color: Colors.amber),
              tooltip: 'Explication sur 50ohm.de (en allemand)',
              onPressed: () => launchURL(
                SolutionIndex.urlFor(result.question.id),
              ),
            ),
        ],
      ),
      body: SafeArea(
        child: ExamQuestionCard(
          question: result,
          selectedAnswer: result.selectedAnswer,
          revealResult: true,
        ),
      ),
    );
  }
}
