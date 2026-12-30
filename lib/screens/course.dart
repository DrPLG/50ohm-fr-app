import 'package:flutter/material.dart';

import 'package:fuenfzigohm/constants.dart';
import 'package:fuenfzigohm/course/course.dart';
import 'package:fuenfzigohm/custom_libs/database.dart';
import 'package:fuenfzigohm/custom_libs/icons.dart';
import 'package:fuenfzigohm/custom_libs/url_launcher.dart';
import 'package:fuenfzigohm/screens/lesson.dart';

/// Sommaire du cours.
class CoursePage extends StatefulWidget {
  const CoursePage({super.key});

  @override
  State<CoursePage> createState() => _CoursePageState();
}

class _CoursePageState extends State<CoursePage> {
  final _course = Course.load();

  /// Chapitres dépliés ; au départ, celui où en est le candidat.
  Set<String>? _open;

  String _currentChapter(Course course) {
    final progress =
        CourseProgress(DatabaseWidget.of(context).settings_database);
    for (final chapter in course.chapters) {
      if (chapter.lessons.any((l) => progress.page(l.id) > 0)) {
        return chapter.title;
      }
    }
    return course.chapters
        .firstWhere((c) => c.lessons.any((l) => !progress.isDone(l.id)),
            orElse: () => course.chapters.first)
        .title;
  }

  @override
  Widget build(BuildContext context) => Scaffold(
        appBar: AppBar(title: const Text('Cours')),
        body: FutureBuilder<Course>(
          future: _course,
          builder: (context, snapshot) {
            if (snapshot.hasError) {
              return const Center(
                  child: Text('Le cours n’a pas pu être chargé.'));
            }
            final course = snapshot.data;
            if (course == null) {
              return const Center(child: CircularProgressIndicator());
            }
            _open ??= {_currentChapter(course)};
            return Center(
              child: ConstrainedBox(
                constraints: const BoxConstraints(maxWidth: 800),
                child: ListView(
                  padding: const EdgeInsets.all(16),
                  children: [
                    for (final chapter in course.chapters)
                      ..._chapter(context, course, chapter),
                    const SizedBox(height: 24),
                    Card(
                      child: ListTile(
                        leading: const Icon(Icons.picture_as_pdf_outlined),
                        title: const Text('Manuels complets en PDF'),
                        subtitle: const Text(
                            'Le cours 50ohm traduit. Il suit le programme '
                            'allemand.'),
                        trailing: const Icon(Icons.open_in_new),
                        onTap: () => launchExternalURL(courseMaterialUrl),
                      ),
                    ),
                    const SizedBox(height: 16),
                    Text(
                      'D’après 50ohm.de (DARC e. V.), traduction 50ohm-fr '
                      'de F4JWI, CC BY 4.0. Texte découpé en étapes et adapté '
                      'à l’examen français.',
                      style: Theme.of(context).textTheme.bodySmall,
                    ),
                  ],
                ),
              ),
            );
          },
        ),
      );

  Iterable<Widget> _chapter(
      BuildContext context, Course course, CourseChapter chapter) sync* {
    final theme = Theme.of(context);
    final progress =
        CourseProgress(DatabaseWidget.of(context).settings_database);
    final open = _open!.contains(chapter.title);
    final count = chapter.lessons.length;
    final finished = chapter.lessons.where((l) => progress.isDone(l.id)).length;
    yield Semantics(
      button: true,
      expanded: open,
      child: InkWell(
        key: ValueKey('chapitre-${chapter.title}'),
        borderRadius: BorderRadius.circular(12),
        onTap: () => setState(() => open
            ? _open!.remove(chapter.title)
            : _open!.add(chapter.title)),
        child: Padding(
          padding: const EdgeInsets.fromLTRB(4, 12, 12, 12),
          child: Row(children: [
            Icon(getMaterialIcon(name: chapter.icon),
                color: theme.colorScheme.primary),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(chapter.title,
                      style: theme.textTheme.titleLarge
                          ?.copyWith(fontWeight: FontWeight.w700)),
                  Text(
                    finished == 0
                        ? '$count leçons'
                        : finished == count
                            ? 'Chapitre terminé'
                            : '$finished sur $count leçons terminées',
                    style: theme.textTheme.bodySmall,
                  ),
                ],
              ),
            ),
            Icon(open ? Icons.expand_less : Icons.expand_more),
          ]),
        ),
      ),
    );
    if (!open) return;
    for (final lesson in chapter.lessons) {
      final page = progress.page(lesson.id);
      final done = progress.isDone(lesson.id);
      yield Card(
        clipBehavior: Clip.antiAlias,
        child: Column(children: [
          ListTile(
            contentPadding:
                const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
            title: Text(lesson.title,
                style: const TextStyle(fontWeight: FontWeight.w600)),
            subtitle: Text(page > 0
                ? 'Reprendre à l’étape ${page + 1} sur ${lesson.pageCount}'
                : done
                    ? 'Leçon terminée'
                    : '${lesson.steps.length} '
                        '${lesson.steps.length > 1 ? 'étapes' : 'étape'}, environ '
                        '${lesson.minutes} min'),
            trailing: done
                ? const Icon(Icons.check_circle, color: Colors.green)
                : const Icon(Icons.chevron_right),
            onTap: () async {
              await Navigator.of(context).push(MaterialPageRoute(
                builder: (_) => LessonPage(
                  lesson: lesson,
                  questions: course.questions,
                  initialPage: page < lesson.pageCount ? page : 0,
                ),
              ));
              if (mounted) setState(() {});
            },
          ),
          if (page > 0)
            LinearProgressIndicator(value: page / lesson.pageCount),
        ]),
      );
    }
  }
}
