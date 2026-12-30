import 'package:flutter/material.dart';

import 'package:fuenfzigohm/course/course.dart';
import 'package:fuenfzigohm/custom_libs/database.dart';
import 'package:fuenfzigohm/widgets/course_blocks.dart';
import 'package:fuenfzigohm/widgets/course_question.dart';

/// Lecture d'une leçon, une étape par page, puis « L'essentiel ».
class LessonPage extends StatefulWidget {
  const LessonPage({
    super.key,
    required this.lesson,
    required this.questions,
    this.initialPage = 0,
  });

  final Lesson lesson;
  final Map<String, Map<String, dynamic>> questions;
  final int initialPage;

  @override
  State<LessonPage> createState() => _LessonPageState();
}

class _LessonPageState extends State<LessonPage> {
  late final _controller = PageController(initialPage: widget.initialPage);
  late int _page = widget.initialPage;
  int _answered = 0;
  int _correct = 0;

  Lesson get lesson => widget.lesson;
  bool get _isLast => _page == lesson.pageCount - 1;

  CourseProgress get _progress =>
      CourseProgress(DatabaseWidget.of(context).settings_database);

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  void _goTo(int page) => _controller.animateToPage(page,
      duration: const Duration(milliseconds: 250), curve: Curves.easeOut);

  void _record(String questionId, String key) {
    setState(() {
      _answered++;
      if (key == 'a') _correct++;
    });
    DatabaseWidget.of(context).learningStateRepository.recordAnswer(
          questionId: questionId,
          correct: key == 'a',
          selectedAnswerKey: key,
          source: 'cours',
        );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(lesson.title,
            maxLines: 2,
            style: lesson.title.length > 20
                ? const TextStyle(fontSize: 17, height: 1.15)
                : null),
        actions: [
          Center(
            child: Padding(
              padding: const EdgeInsets.only(right: 16),
              child: Text('${_page + 1} / ${lesson.pageCount}',
                  semanticsLabel: 'Étape ${_page + 1} sur ${lesson.pageCount}'),
            ),
          ),
        ],
        bottom: PreferredSize(
          preferredSize: const Size.fromHeight(4),
          child: ExcludeSemantics(
            child:
                LinearProgressIndicator(value: (_page + 1) / lesson.pageCount),
          ),
        ),
      ),
      body: PageView.builder(
        controller: _controller,
        itemCount: lesson.pageCount,
        onPageChanged: (page) {
          setState(() => _page = page);
          _progress.setPage(lesson.id, page);
        },
        itemBuilder: (context, index) => index < lesson.steps.length
            ? _LessonScroll(
                key: PageStorageKey('${lesson.id}-$index'),
                child: _step(context, index),
              )
            : _LessonScroll(child: _summary(context)),
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 12),
          child: Row(children: [
            if (_page > 0) ...[
              IconButton.outlined(
                onPressed: () => _goTo(_page - 1),
                tooltip: 'Étape précédente',
                icon: const Icon(Icons.arrow_back),
                constraints: const BoxConstraints(minWidth: 52, minHeight: 52),
              ),
              const SizedBox(width: 12),
            ],
            Expanded(
              child: FilledButton(
                style: FilledButton.styleFrom(
                  minimumSize: const Size.fromHeight(52),
                  foregroundColor: Colors.black,
                ),
                onPressed: () {
                  if (_isLast) {
                    _progress.setDone(lesson.id);
                    Navigator.of(context).pop();
                  } else {
                    _goTo(_page + 1);
                  }
                },
                child: Text(
                  _isLast
                      ? 'Terminer la leçon'
                      : _page == lesson.pageCount - 2
                          ? 'Voir l’essentiel'
                          : 'Continuer',
                  style: const TextStyle(
                      fontSize: 17, fontWeight: FontWeight.w600),
                ),
              ),
            ),
          ]),
        ),
      ),
    );
  }

  Widget _title(BuildContext context, String text) => Semantics(
        header: true,
        child: Text(text,
            style: Theme.of(context)
                .textTheme
                .headlineSmall
                ?.copyWith(fontWeight: FontWeight.w700)),
      );

  Widget _step(BuildContext context, int index) {
    final step = lesson.steps[index];
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        if (index == 0) ...[
          CourseText([
            {'t': 'Objectif : ', 'b': true},
            ...lesson.objective
          ], style: Theme.of(context).textTheme.bodyMedium),
          const SizedBox(height: 16),
        ],
        _title(context, step.title),
        const SizedBox(height: 14),
        CourseBlocks(
          step.blocks,
          questionBuilder: (block) {
            final id = block['id'] as String;
            return CourseQuestion(
              key: ValueKey(id),
              question: widget.questions[id]!,
              explanation:
                  (block['corrige'] as List?)?.cast<Map<String, dynamic>>(),
              onAnswered: (key) => _record(id, key),
            );
          },
        ),
      ],
    );
  }

  Widget _summary(BuildContext context) {
    final theme = Theme.of(context);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        _title(context, 'L’essentiel'),
        const SizedBox(height: 16),
        for (final point in lesson.keyPoints)
          Container(
            margin: const EdgeInsets.only(bottom: 12),
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(
              color: theme.colorScheme.primary.withOpacity(.12),
              borderRadius: BorderRadius.circular(12),
            ),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Padding(
                  padding: const EdgeInsets.only(top: 4, right: 10),
                  child: Icon(Icons.check,
                      size: 20, color: theme.colorScheme.primary),
                ),
                Expanded(child: CourseText(point)),
              ],
            ),
          ),
        if (_answered > 0) ...[
          const SizedBox(height: 8),
          Text(
            '$_correct ${_correct > 1 ? 'bonnes réponses' : 'bonne réponse'} '
            'sur $_answered dans cette leçon.',
            style: theme.textTheme.titleMedium,
            textAlign: TextAlign.center,
          ),
        ],
      ],
    );
  }
}

class _LessonScroll extends StatelessWidget {
  const _LessonScroll({super.key, required this.child});

  final Widget child;

  @override
  Widget build(BuildContext context) => SingleChildScrollView(
        padding: const EdgeInsets.fromLTRB(20, 20, 20, 32),
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 640),
            child: child,
          ),
        ),
      );
}
