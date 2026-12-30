import 'package:flutter/material.dart';

import 'package:fuenfzigohm/custom_libs/solution_index.dart';
import 'package:fuenfzigohm/custom_libs/url_launcher.dart';
import 'package:fuenfzigohm/screens/question.dart';

/// Origine d'une question, affichée sous l'énoncé.
String questionOrigin(Map question) => question['origin'] == '50ohm'
    ? '50ohm traduit · niveau ${const {
        'N': 'bases',
        'E': 'intermédiaire',
        'A': 'avancé',
      }[question['level']] ?? 'non précisé'}'
    : 'Question française';

/// Explication et source, montrées après la réponse. Les questions traduites
/// n'ont pas d'explication dans l'application : elles renvoient à 50ohm.de.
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
    final id = question['number'].toString();
    return Card(
      margin: const EdgeInsets.fromLTRB(16, 16, 16, 8),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text('Explication',
                style: theme.textTheme.titleMedium
                    ?.copyWith(fontWeight: FontWeight.bold)),
            const SizedBox(height: 8),
            if (explanation != null)
              Text.rich(TextSpan(
                children: parseTextWithMath(
                    explanation, theme.textTheme.bodyLarge ?? const TextStyle()),
              ))
            else ...[
              Text(
                'Cette question vient du catalogue allemand. Son explication '
                'se trouve sur 50ohm.de, en allemand.',
                style: theme.textTheme.bodyLarge,
              ),
              const SizedBox(height: 8),
              OutlinedButton.icon(
                onPressed: () => launchURL(SolutionIndex.urlFor(id)),
                icon: const Icon(Icons.open_in_new),
                label: const Text('Voir l’explication (allemand)'),
              ),
            ],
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
