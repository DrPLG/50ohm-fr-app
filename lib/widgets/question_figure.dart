import 'dart:math';

import 'package:flutter/material.dart';
import 'package:flutter_svg/flutter_svg.dart';

const _pngFigures = {'NE209_q', 'NF101_q', 'NF102_q', 'NF103_q', 'NG302_q'};

/// Figures dont les couleurs ont un sens : une inversion les fausserait.
bool figureNeedsTrueColours(String id) =>
    id.startsWith('T2-') || _colourFigures.contains(id);

const _colourFigures = {
  'cours-1109',
  'cours-1110',
  'cours-886',
  'cours-935',
  'cours-936',
  'cours-1114',
  'cours-1116',
  'cours-787',
  'cours-1045',
  'cours-1046',
  'cours-1047',
  'cours-1134',
  'cours-1137',
  'cours-1138',
  'cours-665',
  'cours-666',
  'cours-667',
  'cours-681',
  'cours-727',
  'cours-791',
  'cours-847',
  'cours-869',
  'cours-1018',
  'cours-1058',
  'cours-1078',
  'cours-1013',
  'cours-711',
  'cours-720',
  'cours-1008',
  'cours-868',
  'cours-915',
  'cours-716',
  'cours-878',
  'cours-922',
  'cours-923',
  'cours-943',
  'cours-944',
  'cours-680',
  'cours-740',
  'cours-835',
  'cours-836',
  'cours-837',
  'cours-857',
  'cours-863',
  'cours-864',
  'cours-956',
  'cours-957',
  'cours-958',
  'cours-1071',
  'cours-1072',
  'cours-1073',
  'cours-1074',
  'cours-1021',
  'cours-1025',
  'cours-1038',
  'cours-1039',
  'cours-1040',
  'cours-1041',
  'cours-1081',
  'cours-872',
  'cours-988',
  'cours-991',
  'cours-994',
  'cours-995',
  'cours-996',
  'cours-997',
  'cours-998',
  'cours-999',
  'cours-731',
  'cours-732',
  'cours-733',
  'cours-734',
  'cours-741',
  'cours-866',
  'cours-867',
  'cours-873',
  'cours-874',
  'cours-992',
  'cours-1000',
  'cours-1001',
  'cours-1010',
  'cours-1011',
};

/// Simples symboles : affichés en petit, sinon ils occupent tout l'écran.
const _symbolFigures = {'NG101_q', 'NG102_q', 'cours-544'};

const _invert = ColorFilter.matrix(<double>[
  -1, 0, 0, 0, 255, //
  0, -1, 0, 0, 255, //
  0, 0, -1, 0, 255, //
  0, 0, 0, 1, 0, //
]);

class QuestionFigure extends StatefulWidget {
  const QuestionFigure({
    super.key,
    required this.id,
    this.label = 'Schéma',
    this.useDarkForeground = false,
    this.naturalWidth,
  });

  final String id;
  final String label;

  /// Vrai sur un fond clair imposé (réponse corrigée), même en mode sombre.
  final bool useDarkForeground;

  /// Largeur d'origine d'un schéma français. S'il faut trop le réduire pour
  /// l'écran, il reste lisible et défile horizontalement.
  final double? naturalWidth;

  @override
  State<QuestionFigure> createState() => _QuestionFigureState();
}

class _QuestionFigureState extends State<QuestionFigure> {
  final _scroll = ScrollController();

  @override
  void dispose() {
    _scroll.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final id = widget.id;
    final trueColours = figureNeedsTrueColours(id);
    final dark = Theme.of(context).brightness == Brightness.dark;
    final screen = MediaQuery.sizeOf(context).width;
    return LayoutBuilder(builder: (context, constraints) {
      final available =
          constraints.hasBoundedWidth ? constraints.maxWidth : screen * 0.8;
      final natural = widget.naturalWidth;
      final scrolls = natural != null && available / natural < 0.6;
      final width = _symbolFigures.contains(id)
          ? min(available, 500.0) * 0.35
          : scrolls
              ? natural * 0.8
              : min(available, 500.0);
      Widget image = _pngFigures.contains(id)
          ? Image.asset('assets/svgs/$id.png', width: width)
          : SvgPicture.asset('assets/svgs/$id.svg', width: width);
      if (dark && trueColours) {
        image = ColoredBox(
          color: Colors.white,
          child: Padding(padding: const EdgeInsets.all(4), child: image),
        );
      } else if (dark && !widget.useDarkForeground) {
        image = ColorFiltered(colorFilter: _invert, child: image);
      }
      return Semantics(
        label: widget.label,
        image: true,
        child: ExcludeSemantics(
          child: scrolls
              ? Scrollbar(
                  controller: _scroll,
                  thumbVisibility: true,
                  child: SingleChildScrollView(
                    controller: _scroll,
                    scrollDirection: Axis.horizontal,
                    padding: const EdgeInsets.only(bottom: 14),
                    child: image,
                  ),
                )
              : Center(
                  child: InteractiveViewer(
                    boundaryMargin: const EdgeInsets.all(20),
                    maxScale: 3,
                    panEnabled: false,
                    child: image,
                  ),
                ),
        ),
      );
    });
  }
}
