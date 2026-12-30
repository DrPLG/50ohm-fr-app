import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'package:fuenfzigohm/screens/question.dart';

const questionSearchResultLimit = 100;

class QuestionSearchEntry {
  final String questionId;
  final Map<String, dynamic> data;

  QuestionSearchEntry({
    required this.questionId,
    required this.data,
  });

  late final String searchText = _fold(plainQuestionText([
    data['question'],
    for (final key in ['a', 'b', 'c', 'd']) data['answer_$key'] ?? '',
  ].join(' ')));
}

List<QuestionSearchEntry> buildQuestionSearchIndex(dynamic catalog) {
  final questions = <QuestionSearchEntry>[];

  void visit(dynamic value) {
    if (value is Map) {
      final questionId = value['number']?.toString();
      if (questionId != null && questionId.isNotEmpty) {
        questions.add(
          QuestionSearchEntry(
            questionId: questionId,
            data: value.cast<String, dynamic>(),
          ),
        );
        return;
      }
      for (final child in value.values) {
        visit(child);
      }
    } else if (value is List) {
      for (final child in value) {
        visit(child);
      }
    }
  }

  visit(catalog);
  questions.sort((left, right) => left.questionId.compareTo(right.questionId));
  return questions;
}

String normalizeQuestionNumber(String value) =>
    value.toUpperCase().replaceAll(RegExp(r'[^A-Z0-9]'), '');

List<QuestionSearchEntry> searchQuestionNumbers(
  Iterable<QuestionSearchEntry> questions,
  String query, {
  int limit = questionSearchResultLimit,
}) {
  final normalizedQuery = normalizeQuestionNumber(query);
  if (normalizedQuery.isEmpty) return const [];

  final exact = <QuestionSearchEntry>[];
  final prefixes = <QuestionSearchEntry>[];
  final remaining = <QuestionSearchEntry>[];
  for (final question in questions) {
    final questionId = normalizeQuestionNumber(question.questionId);
    if (questionId == normalizedQuery) {
      exact.add(question);
    } else if (questionId.startsWith(normalizedQuery)) {
      prefixes.add(question);
    } else if (questionId.contains(normalizedQuery)) {
      remaining.add(question);
    }
  }

  return [...exact, ...prefixes, ...remaining].take(limit).toList();
}

/// Énoncé sans balises ni notation LaTeX, pour les listes.
String plainQuestionText(String text) => text
    .replaceAll(RegExp(r'<[^>]*>'), ' ')
    .replaceAllMapped(
        RegExp(r'\\(?:text|mathrm)\{([^}]*)\}'), (match) => match[1]!)
    .replaceAll(r'\Omega', 'Ω')
    .replaceAll(r'\mu', 'µ')
    .replaceAll(r'\lambda', 'λ')
    .replaceAll(r'\cdot', '·')
    .replaceAll(RegExp(r'\\[,;:! ]'), ' ')
    .replaceAll(RegExp(r'[\\\$]'), '')
    .replaceAll('&lt;', '<')
    .replaceAll('&gt;', '>')
    .replaceAll('&amp;', '&')
    .replaceAll(RegExp(r'\s+'), ' ')
    .trim();

String _fold(String value) {
  const accents = 'àâäéèêëîïôöùûüç’';
  const plain = "aaaeeeeiioouuuc'";
  final lower = value.toLowerCase().replaceAll('œ', 'oe');
  return lower.split('').map((letter) {
    final index = accents.indexOf(letter);
    return index < 0 ? letter : plain[index];
  }).join();
}

/// Numéros d'abord, puis questions contenant tous les mots cherchés.
List<QuestionSearchEntry> searchQuestions(
  Iterable<QuestionSearchEntry> questions,
  String query, {
  int limit = questionSearchResultLimit,
}) {
  final results = searchQuestionNumbers(questions, query, limit: limit);
  final words = _fold(query)
      .split(RegExp(r'\s+'))
      .where((word) => word.isNotEmpty)
      .toList();
  if (_fold(query).trim().length < 3) return results;
  final seen = results.map((entry) => entry.questionId).toSet();
  for (final entry in questions) {
    if (results.length >= limit) break;
    if (seen.contains(entry.questionId)) continue;
    if (words.every(entry.searchText.contains)) results.add(entry);
  }
  return results;
}

class QuestionSearchPage extends StatefulWidget {
  const QuestionSearchPage({super.key});

  @override
  State<QuestionSearchPage> createState() => _QuestionSearchPageState();
}

class _QuestionSearchPageState extends State<QuestionSearchPage> {
  bool _loaded = false;
  List<QuestionSearchEntry> _questions = const [];
  List<QuestionSearchEntry> _matches = const [];
  String? _error;

  @override
  void initState() {
    super.initState();
    _loadCatalog();
  }

  Future<void> _loadCatalog() async {
    try {
      final raw =
          await rootBundle.loadString('assets/questions/Questions.json');
      final catalog = jsonDecode(raw) as Map<String, dynamic>;
      final questions = buildQuestionSearchIndex(catalog);
      if (!mounted) return;
      setState(() {
        _loaded = true;
        _questions = questions;
      });
    } catch (error) {
      if (!mounted) return;
      setState(() => _error = 'Les questions n’ont pas pu être chargées.');
      debugPrint('Could not load question search catalog: $error');
    }
  }

  void _search(String query) {
    setState(() {
      _matches = searchQuestions(_questions, query);
    });
  }

  void _openQuestion(QuestionSearchEntry question) {
    Navigator.of(context).push(
      MaterialPageRoute(
        builder: (_) => Question.single(context, question.data),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Chercher une question')),
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            children: [
              TextField(
                key: const Key('question-search-field'),
                autofocus: true,
                enabled: _loaded,
                autocorrect: false,
                decoration: const InputDecoration(
                  labelText: 'Mot ou numéro',
                  hintText: 'Par exemple : filtre, T5-003 ou EB103',
                  prefixIcon: Icon(Icons.search),
                  border: OutlineInputBorder(),
                ),
                onChanged: _search,
                onSubmitted: (query) {
                  final matches = searchQuestions(_questions, query);
                  if (matches.length == 1) _openQuestion(matches.single);
                },
              ),
              const SizedBox(height: 12),
              if (!_loaded && _error == null)
                const Expanded(
                  child: Center(child: CircularProgressIndicator()),
                )
              else if (_error != null)
                Expanded(child: Center(child: Text(_error!)))
              else
                Expanded(
                  child: _matches.isEmpty
                      ? const Center(
                          child: Text(
                            'Tapez au moins trois lettres d’un mot de la '
                            'question, ou un numéro.',
                            textAlign: TextAlign.center,
                          ),
                        )
                      : ListView.separated(
                          itemCount: _matches.length,
                          separatorBuilder: (_, __) => const Divider(height: 1),
                          itemBuilder: (context, index) {
                            final question = _matches[index];
                            return ListTile(
                              leading: const Icon(Icons.quiz_outlined),
                              title: Text(question.questionId),
                              subtitle: Text(
                                plainQuestionText(
                                    question.data['question'].toString()),
                                maxLines: 2,
                                overflow: TextOverflow.ellipsis,
                              ),
                              trailing: const Icon(Icons.chevron_right),
                              onTap: () => _openQuestion(question),
                            );
                          },
                        ),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
