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
    yield Padding(
      padding: const EdgeInsets.fromLTRB(4, 8, 4, 8),
      child: Row(children: [
        Icon(getMaterialIcon(name: chapter.icon),
            color: theme.colorScheme.primary),
        const SizedBox(width: 10),
        Expanded(
          child: Text(chapter.title,
              style: theme.textTheme.titleLarge
                  ?.copyWith(fontWeight: FontWeight.w700)),
        ),
      ]),
    );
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
                    : '${lesson.steps.length} étapes, environ '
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
