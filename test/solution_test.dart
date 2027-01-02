import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_math_fork/flutter_math.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:fuenfzigohm/custom_libs/solution_index.dart';
import 'package:fuenfzigohm/widgets/explanation_card.dart';

/// Toutes les formules d'un corrigé, où qu'elles soient.
Iterable<String> formulas(Object? node) sync* {
  if (node is List) {
    for (final child in node) {
      yield* formulas(child);
    }
  } else if (node is Map) {
    if (node['m'] is String) yield node['m'] as String;
    if (node['type'] == 'formule') {
      yield* (node['lignes'] as List).cast<String>();
    }
    for (final child in node.values) {
      yield* formulas(child);
    }
  }
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  setUpAll(() => SolutionIndex.load(
      loadAsset: (path) => File(path).readAsString()));

  test('les formules des corrigés sont comprises par l’application', () {
    final errors = <String>[];
    for (final id in SolutionIndex.questionIds) {
      for (final tex in formulas(SolutionIndex.blocksFor(id))) {
        final error = Math.tex(tex).parseError;
        if (error != null) errors.add('$id : $tex\n  $error');
      }
    }
    expect(errors, isEmpty, reason: errors.join('\n'));
  });

  testWidgets('chaque corrigé s’affiche sans débordement', (tester) async {
    await tester.binding.setSurfaceSize(const Size(320, 640));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    for (final id in SolutionIndex.questionIds) {
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          key: UniqueKey(),
          body: SingleChildScrollView(
            child: ExplanationCard(question: {'number': id}),
          ),
        ),
      ));
      await tester.pump();
      expect(tester.takeException(), isNull, reason: id);
    }
  });
}
