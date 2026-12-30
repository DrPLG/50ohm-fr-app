import 'dart:math';

import 'package:flutter/material.dart';

import 'package:fuenfzigohm/screens/question.dart';
import 'package:fuenfzigohm/widgets/course_blocks.dart';
import 'package:fuenfzigohm/widgets/question_figure.dart';

/// Question d'examen posée dans une leçon : toucher une réponse la corrige.
class CourseQuestion extends StatefulWidget {
  const CourseQuestion({
    super.key,
    required this.question,
    required this.onAnswered,
    this.explanation,
    this.random,
  });

  final Map<String, dynamic> question;

  /// Correction propre à la leçon ; à défaut, celle du catalogue.
  final List? explanation;

  /// Appelé une seule fois, avec la lettre choisie (« a » est la bonne).
  final void Function(String answerKey) onAnswered;
  final Random? random;

  @override
  State<CourseQuestion> createState() => _CourseQuestionState();
}

class _CourseQuestionState extends State<CourseQuestion>
    with AutomaticKeepAliveClientMixin {
  late final List<String> _keys = ['a', 'b', 'c', 'd']..shuffle(widget.random);
  String? _chosen;

  // La réponse donnée reste affichée quand on change d'étape.
  @override
  bool get wantKeepAlive => _chosen != null;

  void _answer(String key) {
    if (_chosen != null) return;
    setState(() => _chosen = key);
    updateKeepAlive();
    widget.onAnswered(key);
  }

  @override
  Widget build(BuildContext context) {
    super.build(context);
    final theme = Theme.of(context);
    final question = widget.question;
    final explanation = widget.explanation ??
        (question['explanation'] == null
            ? null
            : [
                {'t': question['explanation'].toString()}
              ]);
    final style = theme.textTheme.bodyLarge!;
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        border: Border.all(color: theme.colorScheme.primary, width: 1.5),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text('Question ${question['number']}',
              style: theme.textTheme.bodySmall),
          const SizedBox(height: 6),
          Text.rich(TextSpan(
              children: parseTextWithMath(question['question'].toString(),
                  style.copyWith(fontWeight: FontWeight.w600)))),
          if (question['picture_question'] != null) ...[
            const SizedBox(height: 12),
            QuestionFigure(
              id: question['picture_question'].toString(),
              naturalWidth: question['picture_width'] as double?,
              label: question['picture_label']?.toString() ?? 'Schéma',
            ),
          ],
          for (final key in _keys) ...[
            const SizedBox(height: 8),
            _answerTile(key, style),
          ],
          if (_chosen != null) ...[
            const SizedBox(height: 14),
            Semantics(
              liveRegion: true,
              child: Text(
                _chosen == 'a' ? 'Bonne réponse !' : 'Pas tout à fait.',
                style: style.copyWith(fontWeight: FontWeight.w700),
              ),
            ),
            if (explanation != null) ...[
              const SizedBox(height: 4),
              CourseText(explanation, style: style),
            ],
          ],
        ],
      ),
    );
  }

  Widget _answerTile(String key, TextStyle style) {
    final theme = Theme.of(context);
    final right = _chosen != null && key == 'a';
    final wrong = _chosen == key && key != 'a';
    final color = right
        ? Colors.green
        : wrong
            ? Colors.red
            : theme.colorScheme.onSurface;
    return Material(
      color: color.withOpacity(right || wrong ? .18 : .05),
      borderRadius: BorderRadius.circular(10),
      child: InkWell(
        key: ValueKey('${widget.question['number']}-$key'),
        borderRadius: BorderRadius.circular(10),
        onTap: _chosen == null ? () => _answer(key) : null,
        child: ConstrainedBox(
          constraints: const BoxConstraints(minHeight: 48),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            child: Row(children: [
              Expanded(
                child: Text.rich(TextSpan(
                    children: parseTextWithMath(
                        widget.question['answer_$key'].toString(), style))),
              ),
              if (right)
                const Icon(Icons.check_circle,
                    color: Colors.green, semanticLabel: 'Bonne réponse'),
              if (wrong)
                const Icon(Icons.cancel,
                    color: Colors.red, semanticLabel: 'Votre réponse, fausse'),
            ]),
          ),
        ),
      ),
    );
  }
}
