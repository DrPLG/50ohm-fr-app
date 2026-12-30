import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:flutter_svg/flutter_svg.dart';

import 'package:fuenfzigohm/ui/welcome/bloc/welcome_bloc.dart';
import 'package:fuenfzigohm/repository/models/course_class.dart';

class WelcomeLayout extends StatelessWidget {
  const WelcomeLayout({super.key});

  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: BlocBuilder<WelcomeBloc, WelcomeState>(
        builder: (context, state) {
          return AnimatedSwitcher(
            duration: Durations.short4,
            child: _getScreen(context, state.status),
          );
        },
      ),
    );
  }

  Widget _getScreen(BuildContext context, WelcomeStatus status) {
    if (status == WelcomeStatus.initial) {
      return WelcomeGreeting();
    } else if (status == WelcomeStatus.courseSelection) {
      return WelcomeCourseSelection();
    }
    return Container();
  }
}

class WelcomeGreeting extends StatelessWidget {
  const WelcomeGreeting({super.key});

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Expanded(
          child: SvgPicture.asset(
            "assets/welcome/Icons.svg",
            clipBehavior: Clip.none,
            fit: BoxFit.cover,
          ),
        ),
        Container(
          decoration: BoxDecoration(
              gradient: LinearGradient(
            colors: [
              Theme.of(context).canvasColor.withOpacity(0.0),
              Theme.of(context).canvasColor,
            ],
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            stops: [0, 0.1],
          )),
          child: Padding(
            padding:
                const EdgeInsets.symmetric(vertical: 8.0, horizontal: 16.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              mainAxisAlignment: MainAxisAlignment.end,
              children: [
                Text(
                  "Bienvenue !",
                  style: Theme.of(context).textTheme.headlineLarge,
                ),
                SizedBox(height: 8.0),
                Text(
                  "Préparez l’examen radioamateur français : réglementation et technique.",
                  style: Theme.of(context).textTheme.titleLarge,
                ),
                SizedBox(height: 16.0),
                TextButton(
                  style: TextButton.styleFrom(
                    foregroundColor: Theme.of(context).colorScheme.onPrimary,
                    backgroundColor: Theme.of(context).colorScheme.primary,
                  ),
                  onPressed: () {
                    BlocProvider.of<WelcomeBloc>(context)
                        .add(WelcomeStartEvent());
                  },
                  child: Text("Commencer"),
                ),
              ],
            ),
          ),
        ),
      ],
    );
  }
}

class WelcomeCourseSelection extends StatelessWidget {
  const WelcomeCourseSelection({super.key});

  Future<void> _goBack(BuildContext context) async {
    final bloc = context.read<WelcomeBloc>();
    if (bloc.settingRepository.courseClass.isEmpty) {
      bloc.add(WelcomeBackEvent());
      return;
    }

    await bloc.settingRepository.setShowWelcomeScreen(true);
    if (!context.mounted) return;
    Navigator.of(context).maybePop();
  }

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, constraints) {
        return Stack(
          children: [
            Positioned.fill(
              child: Opacity(
                opacity: 0.09,
                child: SvgPicture.asset(
                  'assets/welcome/Icons.svg',
                  clipBehavior: Clip.none,
                  fit: BoxFit.cover,
                ),
              ),
            ),
            SingleChildScrollView(
              padding: const EdgeInsets.symmetric(horizontal: 20),
              child: Center(
                child: ConstrainedBox(
                  constraints: const BoxConstraints(maxWidth: 760),
                  child: ConstrainedBox(
                    constraints: BoxConstraints(
                      minHeight: constraints.maxHeight,
                    ),
                    child: IntrinsicHeight(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.stretch,
                        children: [
                          Padding(
                            padding: const EdgeInsets.only(top: 32, bottom: 40),
                            child: Column(
                              children: [
                                Icon(
                                  Icons.school_outlined,
                                  size: 72,
                                  color: Theme.of(context).colorScheme.primary,
                                ),
                                const SizedBox(height: 20),
                                Text(
                                  'Que préparez-vous ?',
                                  textAlign: TextAlign.center,
                                  style: Theme.of(context)
                                      .textTheme
                                      .headlineMedium
                                      ?.copyWith(fontWeight: FontWeight.bold),
                                ),
                                const SizedBox(height: 20),
                                Text(
                                  'L’examen comporte deux épreuves. Vous '
                                  'pourrez changer ce choix dans les réglages.',
                                  textAlign: TextAlign.center,
                                  style: Theme.of(context).textTheme.titleMedium,
                                ),
                              ],
                            ),
                          ),
                          const Spacer(),
                          _CourseSelectionCard(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.stretch,
                              children: [
                                for (final option in courseOptions)
                                  Padding(
                                    padding: const EdgeInsets.symmetric(
                                        vertical: 6),
                                    child: _CourseButton(option: option),
                                  ),
                              ],
                            ),
                          ),
                          const SizedBox(height: 24),
                          OutlinedButton.icon(
                            onPressed: () async => _goBack(context),
                            icon: const Icon(Icons.arrow_back),
                            label: const Text('Retour'),
                          ),
                          const SizedBox(height: 32),
                        ],
                      ),
                    ),
                  ),
                ),
              ),
            ),
          ],
        );
      },
    );
  }
}

class _CourseSelectionCard extends StatelessWidget {
  final Widget child;

  const _CourseSelectionCard({required this.child});

  @override
  Widget build(BuildContext context) {
    return DecoratedBox(
      decoration: BoxDecoration(
        color: Theme.of(context).colorScheme.surface.withOpacity(0.94),
        borderRadius: BorderRadius.circular(20),
      ),
      child: Padding(
        padding: const EdgeInsets.all(24),
        child: child,
      ),
    );
  }
}

class CourseSelectionOption {
  final String title;
  final String subtitle;
  final Set<int> course;
  final Color color;

  const CourseSelectionOption({
    required this.title,
    required this.subtitle,
    required this.course,
    required this.color,
  });
}

const courseOptions = [
  CourseSelectionOption(
    title: 'Examen complet',
    subtitle: 'Réglementation et technique',
    course: CourseClass.COURSE_COMPLETE,
    color: CourseClass.COMPLETE_COLOR,
  ),
  CourseSelectionOption(
    title: 'Réglementation seule',
    subtitle: 'Règles, codes, brouillages, sécurité',
    course: CourseClass.COURSE_REGULATION,
    color: CourseClass.REGULATION_COLOR,
  ),
  CourseSelectionOption(
    title: 'Technique seule',
    subtitle: 'Électricité, composants, circuits, antennes',
    course: CourseClass.COURSE_TECHNIQUE,
    color: CourseClass.TECHNIQUE_COLOR,
  ),
];

class _CourseButton extends StatelessWidget {
  final CourseSelectionOption option;

  const _CourseButton({
    required this.option,
  });

  @override
  Widget build(BuildContext context) {
    return TextButton(
      style: TextButton.styleFrom(
        foregroundColor: Colors.white,
        backgroundColor: option.color,
        padding: EdgeInsets.symmetric(
          horizontal: 8,
          vertical: 16,
        ),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(10),
        ),
      ),
      onPressed: () => BlocProvider.of<WelcomeBloc>(context).add(
        WelcomeCourseSelectEvent(course: option.course),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Text(
            option.title,
            textAlign: TextAlign.center,
            style: Theme.of(context).textTheme.titleLarge?.copyWith(
                  color: Colors.white,
                ),
          ),
          ...[
            const SizedBox(height: 8),
            Text(
              option.subtitle,
              textAlign: TextAlign.center,
              style: Theme.of(context).textTheme.titleMedium?.copyWith(
                    color: Colors.white,
                  ),
            ),
          ],
        ],
      ),
    );
  }
}
