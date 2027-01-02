import 'package:flutter/material.dart';

import 'package:fuenfzigohm/custom_libs/solution_index.dart';
import 'package:fuenfzigohm/screens/question.dart';
import 'package:fuenfzigohm/widgets/course_blocks.dart';

/// Origine d'une question, affichée sous l'énoncé.
String questionOrigin(Map question) => question['origin'] == '50ohm'
    ? '50ohm traduit · niveau ${const {
        'N': 'bases',
        'E': 'intermédiaire',
        'A': 'avancé',
      }[question['level']] ?? 'non précisé'}'
    : 'Question française';

/// Explication et source, montrées après la réponse. Les questions traduites
/// ont, quand 50ohm.de en propose un, le corrigé traduit en français.
class ExplanationCard extends StatelessWidget {
  const ExplanationCard({super.key, required this.question});

  final Map question;

  static bool hasContent(Map question) =>
      question['explanation'] != null ||
      SolutionIndex.hasSolution(question['number'].toString());

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final explanation = question['explanation']?.toString();
    final source = question['source']?.toString();
    return Card(
      margin: const EdgeInsets.fromLTRB(16, 16, 16, 8),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(explanation != null ? 'Explication' : 'Corrigé',
                style: theme.textTheme.titleMedium
                    ?.copyWith(fontWeight: FontWeight.bold)),
            const SizedBox(height: 8),
            if (explanation != null)
              Text.rich(TextSpan(
                children: parseTextWithMath(
                    explanation, theme.textTheme.bodyLarge ?? const TextStyle()),
              ))
            else
              SolutionContent(questionId: question['number'].toString()),
            if (source != null) ...[
              const SizedBox(height: 10),
              Text('Source : $source', style: theme.textTheme.bodySmall),
            ],
          ],
        ),
      ),
    );
  }
}

/// Le corrigé d'une question et son origine.
class SolutionContent extends StatelessWidget {
  const SolutionContent({super.key, required this.questionId});

  final String questionId;

  @override
  Widget build(BuildContext context) => Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          CourseBlocks(
            SolutionIndex.blocksFor(questionId),
            // Un corrigé ne contient pas de question.
            questionBuilder: (_) => const SizedBox.shrink(),
          ),
          const SizedBox(height: 14),
          Text('Corrigé de 50ohm.de (DARC e. V., CC BY 4.0), traduit et adapté.',
              style: Theme.of(context).textTheme.bodySmall),
        ],
      );
}

/// Le corrigé seul, ouvert depuis l'ampoule de l'entraînement.
class SolutionPage extends StatelessWidget {
  const SolutionPage({super.key, required this.questionId});

  final String questionId;

  @override
  Widget build(BuildContext context) => Scaffold(
        appBar: AppBar(title: Text('Corrigé $questionId')),
        body: SafeArea(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(16),
            child: SolutionContent(questionId: questionId),
          ),
        ),
      );
}
