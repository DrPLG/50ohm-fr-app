import 'dart:convert';

import 'package:flutter/services.dart';

typedef SolutionIndexAssetLoader = Future<String> Function(String path);

/// Corrigés des questions traduites, en blocs comme les leçons. Le fichier est
/// construit par tool/fr/construire_corriges.py depuis 50ohm-fr.
class SolutionIndex {
  static const assetPath = 'assets/questions/corriges.json';
  static Map<String, dynamic> _solutions = const {};

  static Future<void> load({SolutionIndexAssetLoader? loadAsset}) async {
    final loader = loadAsset ?? rootBundle.loadString;
    _solutions = jsonDecode(await loader(assetPath)) as Map<String, dynamic>;
  }

  static Iterable<String> get questionIds => _solutions.keys;

  static bool hasSolution(String questionId) =>
      _solutions.containsKey(questionId);

  static List<Map<String, dynamic>> blocksFor(String questionId) =>
      (_solutions[questionId] as List).cast<Map<String, dynamic>>();
}
