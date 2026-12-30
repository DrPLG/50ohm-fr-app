import 'package:fuenfzigohm/custom_libs/database.dart';
import 'package:fuenfzigohm/exam/exam_simulation.dart';
import 'package:fuenfzigohm/learning_state/reset_learning_state.dart';
import 'package:fuenfzigohm/learning/learning_mode.dart';
import 'package:fuenfzigohm/main.dart';
import 'package:flutter/material.dart';
import 'package:settings_ui/settings_ui.dart';

class Settingspage extends StatefulWidget {
  @override
  _settingsstate createState() => _settingsstate();
}

class _settingsstate extends State<Settingspage> {
  final List<MapEntry<String, double>> _fontScaleOptions = const [
    MapEntry("Très petite", 0.8),
    MapEntry("Petite", 0.9),
    MapEntry("Normale", 1.0),
    MapEntry("Grande", 1.15),
    MapEntry("Très grande", 1.3),
  ];

  @override
  void initState() {
    super.initState();
  }

  String _fontScaleLabel(double fontScale) {
    for (final option in _fontScaleOptions) {
      if (option.value == fontScale) {
        return option.key;
      }
    }

    return "Normale";
  }

  String _themeModeLabel(ThemeMode mode) {
    switch (mode) {
      case ThemeMode.light:
        return "Clair";
      case ThemeMode.dark:
        return "Sombre";
      case ThemeMode.system:
        return "Comme le téléphone";
    }
  }

  Future<void> _showFontSizeDialog(
    BuildContext context,
    AppSettingsScope appSettings,
  ) async {
    double selectedFontScale = appSettings.fontScale;

    final newFontScale = await showDialog<double>(
      context: context,
      builder: (dialogContext) {
        return StatefulBuilder(
          builder: (context, setDialogState) {
            return AlertDialog(
              title: const Text("Taille du texte"),
              content: Column(
                mainAxisSize: MainAxisSize.min,
                children: _fontScaleOptions.map((option) {
                  return RadioListTile<double>(
                    title: Text(option.key),
                    value: option.value,
                    groupValue: selectedFontScale,
                    onChanged: (value) {
                      if (value == null) {
                        return;
                      }

                      setDialogState(() {
                        selectedFontScale = value;
                      });
                    },
                  );
                }).toList(),
              ),
              actions: [
                TextButton(
                  onPressed: () => Navigator.of(dialogContext).pop(),
                  child: const Text("Annuler"),
                ),
                FilledButton(
                  onPressed: () =>
                      Navigator.of(dialogContext).pop(selectedFontScale),
                  child: const Text("Enregistrer"),
                ),
              ],
            );
          },
        );
      },
    );

    if (newFontScale != null) {
      appSettings.onFontScaleChanged(newFontScale);
    }
  }

  Future<void> _showThemeModeDialog(
    BuildContext context,
    AppSettingsScope appSettings,
  ) async {
    ThemeMode selectedThemeMode = appSettings.themeMode;

    final newThemeMode = await showDialog<ThemeMode>(
      context: context,
      builder: (dialogContext) {
        return StatefulBuilder(
          builder: (context, setDialogState) {
            return AlertDialog(
              title: const Text("Apparence"),
              content: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  RadioListTile<ThemeMode>(
                    title: const Text("Clair"),
                    value: ThemeMode.light,
                    groupValue: selectedThemeMode,
                    onChanged: (value) {
                      if (value == null) {
                        return;
                      }

                      setDialogState(() {
                        selectedThemeMode = value;
                      });
                    },
                  ),
                  RadioListTile<ThemeMode>(
                    title: const Text("Sombre"),
                    value: ThemeMode.dark,
                    groupValue: selectedThemeMode,
                    onChanged: (value) {
                      if (value == null) {
                        return;
                      }

                      setDialogState(() {
                        selectedThemeMode = value;
                      });
                    },
                  ),
                  RadioListTile<ThemeMode>(
                    title: const Text("Comme le téléphone"),
                    value: ThemeMode.system,
                    groupValue: selectedThemeMode,
                    onChanged: (value) {
                      if (value == null) {
                        return;
                      }

                      setDialogState(() {
                        selectedThemeMode = value;
                      });
                    },
                  ),
                ],
              ),
              actions: [
                TextButton(
                  onPressed: () => Navigator.of(dialogContext).pop(),
                  child: const Text("Annuler"),
                ),
                FilledButton(
                  onPressed: () =>
                      Navigator.of(dialogContext).pop(selectedThemeMode),
                  child: const Text("Enregistrer"),
                ),
              ],
            );
          },
        );
      },
    );

    if (newThemeMode != null) {
      appSettings.onThemeModeChanged(newThemeMode);
    }
  }

  Future<void> _confirmLearningStateReset(BuildContext context) async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (dialogContext) => AlertDialog(
        title: const Text("Effacer la progression ?"),
        content: const Text(
          "Toutes vos réponses seront supprimées définitivement. Vos réglages "
          "et vos marque-pages seront conservés.",
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(dialogContext).pop(false),
            child: const Text("Annuler"),
          ),
          FilledButton(
            style: FilledButton.styleFrom(
              backgroundColor: Theme.of(context).colorScheme.error,
              foregroundColor: Theme.of(context).colorScheme.onError,
            ),
            onPressed: () => Navigator.of(dialogContext).pop(true),
            child: const Text("Effacer"),
          ),
        ],
      ),
    );

    if (confirmed != true || !mounted) return;

    await resetLearningState(
      repository: DatabaseWidget.of(context).learningStateRepository,
      legacyProgressBox: DatabaseWidget.of(context).prog_database,
    );

    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text("La progression a été effacée.")),
    );
  }

  Future<void> _showLearningModeDialog() async {
    final settings = DatabaseWidget.of(context).settings_database;
    final selectedMode = LearningMode.read(settings);
    final mode = await showDialog<LearningMode>(
      context: context,
      builder: (dialogContext) => SimpleDialog(
        title: const Text('Ordre de révision'),
        children: [
          RadioGroup<LearningMode>(
            groupValue: selectedMode,
            onChanged: (value) => Navigator.of(dialogContext).pop(value),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: LearningMode.values.map((mode) {
                return RadioListTile<LearningMode>(
                  title: Text(mode.label),
                  subtitle: Text(mode.description),
                  value: mode,
                );
              }).toList(),
            ),
          ),
        ],
      ),
    );
    if (mode == null || !mounted) return;
    await mode.save(settings);
    if (mounted) setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    final learningMode =
        LearningMode.read(DatabaseWidget.of(context).settings_database);
    final appSettings = AppSettingsScope.of(context);

    return Scaffold(
      appBar: AppBar(
        leading: BackButton(
          onPressed: () {
            Navigator.of(context).pop();
            Navigator.of(context).pop();
            Navigator.of(context).pushNamed("/learn");
          },
        ),
        title: Text("Réglages"),
      ),
      body: SettingsList(
        sections: [
          SettingsSection(
            margin: EdgeInsetsDirectional.all(8.0),
            title: Text('Affichage et révision'),
            tiles: <SettingsTile>[
              SettingsTile.navigation(
                title: Text("Taille du texte"),
                value: Text(_fontScaleLabel(appSettings.fontScale)),
                description: Text("S’applique à toute l’application."),
                trailing: Icon(Icons.keyboard_arrow_right),
                onPressed: (BuildContext context) {
                  _showFontSizeDialog(context, appSettings);
                },
              ),
              SettingsTile.navigation(
                title: Text("Apparence"),
                value: Text(_themeModeLabel(appSettings.themeMode)),
                description: Text("Fond clair, fond sombre ou réglage du téléphone."),
                trailing: Icon(Icons.keyboard_arrow_right),
                onPressed: (BuildContext context) {
                  _showThemeModeDialog(context, appSettings);
                },
              ),
              SettingsTile.navigation(
                title: Text("Épreuves à préparer"),
                description: Text(
                  "Les deux épreuves, ou une seule si vous avez déjà réussi l’autre.",
                ),
                trailing: Icon(Icons.keyboard_arrow_right),
                onPressed: (BuildContext context) {
                  DatabaseWidget.of(
                    context,
                  ).settings_database.delete("welcomePage");
                  Navigator.of(context).pushNamed("/welcome");
                },
              ),
              SettingsTile.navigation(
                title: const Text('Ordre de révision'),
                value: Text(learningMode.label),
                description: Text(learningMode.description),
                trailing: const Icon(Icons.keyboard_arrow_right),
                onPressed: (_) => _showLearningModeDialog(),
              ),
              SettingsTile.switchTile(
                title: const Text('Questions traduites à l’examen blanc'),
                description: const Text(
                    'Activé : jusqu’à la moitié des questions vient du '
                    'catalogue 50ohm traduit. Désactivé : questions '
                    'françaises seulement.'),
                initialValue: DatabaseWidget.of(context)
                        .settings_database
                        .get(examTranslatedSettingsKey) !=
                    false,
                onToggle: (value) async {
                  await DatabaseWidget.of(context)
                      .settings_database
                      .put(examTranslatedSettingsKey, value);
                  if (mounted) setState(() {});
                },
              ),
            ],
          ),
          SettingsSection(
            margin: EdgeInsetsDirectional.all(8.0),
            title: Text(
              'Remise à zéro',
              style: TextStyle(color: Theme.of(context).colorScheme.error),
            ),
            tiles: <SettingsTile>[
              SettingsTile(
                leading: Icon(
                  Icons.delete_forever,
                  color: Theme.of(context).colorScheme.error,
                ),
                title: Text(
                  "Effacer la progression",
                  style: TextStyle(
                    color: Theme.of(context).colorScheme.error,
                  ),
                ),
                description: Text(
                  "Supprime toutes les réponses enregistrées. "
                  "Les réglages et les marque-pages sont conservés.",
                ),
                onPressed: _confirmLearningStateReset,
              ),
            ],
          ),
        ],
      ),
    );
  }
}
