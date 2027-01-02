import 'package:flutter/material.dart';
import 'package:flutter_math_fork/flutter_math.dart';

import 'package:fuenfzigohm/widgets/question_figure.dart';

/// Texte du cours : morceaux {t: texte}, {m: formule} ou {c: pastille de
/// couleur}, b = gras, i = italique.
class CourseText extends StatelessWidget {
  const CourseText(this.content, {super.key, this.style, this.textAlign});

  final List content;
  final TextStyle? style;
  final TextAlign? textAlign;

  @override
  Widget build(BuildContext context) {
    final base =
        style ?? Theme.of(context).textTheme.bodyLarge!.copyWith(height: 1.55);
    return Text.rich(
      TextSpan(style: base, children: [
        for (final part in content.cast<Map>())
          if (part['m'] != null)
            WidgetSpan(
              alignment: PlaceholderAlignment.middle,
              // La taille du texte vient déjà du Text englobant.
              child: FittedBox(
                fit: BoxFit.scaleDown,
                child: Math.tex(part['m'] as String, textStyle: base),
              ),
            )
          else if (part['c'] != null)
            WidgetSpan(
              alignment: PlaceholderAlignment.middle,
              child: Container(
                width: 14,
                height: 14,
                margin: const EdgeInsets.only(right: 6),
                decoration: BoxDecoration(
                  color: _hexColor(part['c'] as String),
                  shape: BoxShape.circle,
                  border: Border.all(color: Colors.grey),
                ),
              ),
            )
          else
            TextSpan(
              text: part['t'] as String,
              style: TextStyle(
                fontWeight: part['b'] == true ? FontWeight.w700 : null,
                fontStyle: part['i'] == true ? FontStyle.italic : null,
              ),
            ),
      ]),
      textAlign: textAlign,
    );
  }
}

Color _hexColor(String hex) =>
    Color(0xFF000000 | int.parse(hex.substring(1), radix: 16));

class _BoxLook {
  const _BoxLook(this.title, this.icon, this.color);

  final String title;
  final IconData icon;
  final Color color;
}

const _defaultBox = _BoxLook('À noter', Icons.info_outline, Colors.blueGrey);
const _boxes = {
  'indepth': _BoxLook('Pour aller plus loin', Icons.search, Colors.indigo),
  'tip': _BoxLook('Astuce', Icons.lightbulb_outline, Colors.green),
  'attention': _BoxLook('Attention', Icons.warning_amber, Colors.orange),
  'warning': _BoxLook('Attention', Icons.warning_amber, Colors.orange),
  'danger': _BoxLook('Danger', Icons.dangerous_outlined, Colors.red),
  'unit': _BoxLook('Unité', Icons.straighten, Colors.teal),
  'person': _BoxLook('Le saviez-vous ?', Icons.person_outline, Colors.purple),
  'wordorigin':
      _BoxLook('Origine du mot', Icons.menu_book_outlined, Colors.purple),
  'france': _BoxLook('En France', Icons.flag_outlined, Colors.blue),
  'exemple': _BoxLook('Exemple résolu', Icons.edit_outlined, Colors.teal),
};

/// Affiche les blocs d'une étape. Les questions sont fournies par l'écran.
class CourseBlocks extends StatelessWidget {
  const CourseBlocks(this.blocks, {super.key, required this.questionBuilder});

  final List<Map<String, dynamic>> blocks;
  final Widget Function(Map<String, dynamic> block) questionBuilder;

  @override
  Widget build(BuildContext context) => Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          for (final (index, block) in blocks.indexed) ...[
            if (index > 0) const SizedBox(height: 16),
            _block(context, block),
          ],
        ],
      );

  Widget _block(BuildContext context, Map<String, dynamic> block) =>
      switch (block['type']) {
        'texte' => CourseText(block['contenu'] as List),
        'titre' => Semantics(
            header: true,
            child: CourseText(block['contenu'] as List,
                style: Theme.of(context)
                    .textTheme
                    .titleMedium!
                    .copyWith(fontWeight: FontWeight.w700)),
          ),
        'formule' => CourseFormula((block['lignes'] as List).cast<String>()),
        'puces' || 'numeros' => _list(context, block),
        'tableau' => _table(context, block),
        'figure' => _figure(context, block),
        'encart' => _box(context, block),
        'question' => questionBuilder(block),
        _ => throw ArgumentError('Bloc de cours inconnu : ${block['type']}'),
      };

  Widget _list(BuildContext context, Map<String, dynamic> block) {
    final primary = Theme.of(context).colorScheme.primary;
    final style = Theme.of(context).textTheme.bodyLarge!.copyWith(height: 1.55);
    return Column(
      children: [
        for (final (index, item) in (block['elements'] as List).indexed)
          Padding(
            padding: EdgeInsets.only(top: index == 0 ? 0 : 10),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                ConstrainedBox(
                  constraints: const BoxConstraints(minWidth: 24),
                  child: Text(
                    block['type'] == 'numeros'
                        ? '${index + (block['debut'] as int? ?? 1)}.'
                        : '•',
                    style: style.copyWith(
                        color: primary, fontWeight: FontWeight.w800),
                  ),
                ),
                Expanded(child: CourseText(item as List)),
              ],
            ),
          ),
      ],
    );
  }

  /// Tableau à la largeur de l'écran ; trop large, il défile sur le côté.
  Widget _table(BuildContext context, Map<String, dynamic> block) {
    final theme = Theme.of(context);
    final style = theme.textTheme.bodyMedium!;
    final head = (block['entete'] as List).cast<List>();
    Widget cell(List content, [FontWeight? weight]) => Padding(
          padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 9),
          child: CourseText(content,
              style: style.copyWith(fontWeight: weight, letterSpacing: 0)),
        );
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Text(block['legende'] as String,
            style: theme.textTheme.bodyMedium!
                .copyWith(fontWeight: FontWeight.w700)),
        const SizedBox(height: 6),
        LayoutBuilder(
          builder: (context, constraints) => SingleChildScrollView(
            scrollDirection: Axis.horizontal,
            child: ConstrainedBox(
              constraints: BoxConstraints(minWidth: constraints.maxWidth),
              child: Table(
                // La première colonne passe à la ligne si elle est longue.
                // La dernière prend la place qui reste.
                columnWidths: {
                  head.length - 1: const IntrinsicColumnWidth(flex: 1),
                  0: MinColumnWidth(const IntrinsicColumnWidth(),
                      FixedColumnWidth(constraints.maxWidth * .6)),
                },
                defaultColumnWidth: const IntrinsicColumnWidth(),
                defaultVerticalAlignment: TableCellVerticalAlignment.middle,
                border: TableBorder(
                  horizontalInside: BorderSide(color: theme.dividerColor),
                ),
                children: [
                  TableRow(
                    decoration: BoxDecoration(
                      color: theme.colorScheme.primary.withOpacity(.12),
                    ),
                    children: [
                      for (final content in head) cell(content, FontWeight.w700)
                    ],
                  ),
                  for (final row in (block['lignes'] as List).cast<List>())
                    TableRow(children: [
                      for (final content in row.cast<List>()) cell(content)
                    ]),
                ],
              ),
            ),
          ),
        ),
      ],
    );
  }

  Widget _figure(BuildContext context, Map<String, dynamic> block) => Column(
        children: [
          if (block['photo'] == true)
            Semantics(
              label: block['description'] as String,
              image: true,
              child: ConstrainedBox(
                constraints:
                    const BoxConstraints(maxWidth: 340, maxHeight: 400),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(12),
                  child: Image.asset('assets/cours/${block['id']}.jpg',
                      excludeFromSemantics: true),
                ),
              ),
            )
          else
            QuestionFigure(
              id: block['id'] as String,
              label: block['description'] as String,
            ),
          const SizedBox(height: 6),
          CourseText(block['legende'] as List,
              style: Theme.of(context).textTheme.bodySmall,
              textAlign: TextAlign.center),
        ],
      );

  Widget _box(BuildContext context, Map<String, dynamic> block) {
    final look = _boxes[block['genre']] ?? _defaultBox;
    final dark = Theme.of(context).brightness == Brightness.dark;
    final accent = Color.lerp(
        look.color, dark ? Colors.white : Colors.black, dark ? .45 : .25)!;
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: look.color.withOpacity(dark ? .20 : .09),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(children: [
            Icon(look.icon, size: 20, color: accent),
            const SizedBox(width: 8),
            Expanded(
              child: Text(look.title,
                  style: TextStyle(color: accent, fontWeight: FontWeight.w700)),
            ),
          ]),
          const SizedBox(height: 8),
          CourseBlocks(
            (block['blocs'] as List).cast<Map<String, dynamic>>(),
            questionBuilder: questionBuilder,
          ),
        ],
      ),
    );
  }
}

/// Formule mise en valeur. Trop large pour l'écran, elle passe à la ligne au
/// signe « = » au lieu de devenir illisible. Un calcul peut avoir plusieurs
/// lignes.
class CourseFormula extends StatelessWidget {
  const CourseFormula(this.lines, {super.key});

  final List<String> lines;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 16),
      decoration: BoxDecoration(
        color: theme.colorScheme.primary.withOpacity(.12),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Column(
        children: [
          for (final (index, line) in lines.indexed) ...[
            if (index > 0) const SizedBox(height: 14),
            _line(line, theme.textTheme.titleLarge!),
          ],
        ],
      ),
    );
  }

  // Entre accolades, le point de multiplication n'est pas un lieu de coupure.
  static String _keepProducts(String tex) =>
      tex.replaceAll(r'\cdot', r'\;{\cdot}\;');

  Widget _line(String tex, TextStyle style) => Wrap(
        alignment: WrapAlignment.center,
        crossAxisAlignment: WrapCrossAlignment.center,
        // La coupure au signe « = » supprime l'espace qui le suit.
        spacing: 5,
        runSpacing: 10,
        children: [
          for (final part in Math.tex(_keepProducts(tex), textStyle: style)
              .texBreak()
              .parts)
            FittedBox(fit: BoxFit.scaleDown, child: part),
        ],
      );
}
