import 'package:flutter/material.dart';
import 'package:settings_ui/settings_ui.dart';

import 'package:fuenfzigohm/custom_libs/url_launcher.dart';

class QuestionsLicensePage extends StatelessWidget {
  const QuestionsLicensePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Sources des questions')),
      body: SettingsList(sections: [
        SettingsSection(
          title: const Text('Questions françaises'),
          tiles: [
            SettingsTile(
              title: const Text('600 questions originales'),
              description: const Text(
                  'Écrites pour cette application d’après le programme de '
                  'l’examen français. Ce ne sont pas les questions de l’ANFR. '
                  'Le texte officiel utilisé est cité sous chaque explication.'),
            ),
          ],
        ),
        SettingsSection(
          title: const Text('Questions traduites'),
          tiles: [
            SettingsTile(
              title: const Text('Bundesnetzagentur, 3e édition, mars 2024'),
              description: const Text(
                  '« Prüfungsfragen zum Erwerb von '
                  'Amateurfunkprüfungsbescheinigungen ».\n\n'
                  'Modifications : traduction en français, choix des questions '
                  'conformes au programme français, légendes des figures '
                  'traduites, corrections mineures.'),
              onPressed: (_) =>
                  launchExternalURL('https://www.bundesnetzagentur.de/amateurfunk'),
            ),
            SettingsTile(
              title: const Text('Licence du catalogue allemand'),
              description: const Text(
                  'Datenlizenz Deutschland – Namensnennung – Version 2.0\n'
                  'www.govdata.de/dl-de/by-2-0'),
              onPressed: (_) =>
                  launchExternalURL('https://www.govdata.de/dl-de/by-2-0'),
            ),
            SettingsTile(
              title: const Text('Licence de la traduction et de 50ohm.de'),
              description: const Text(
                  'Creative Commons Attribution 4.0 International\n'
                  'creativecommons.org/licenses/by/4.0'),
              onPressed: (_) => launchExternalURL(
                  'https://creativecommons.org/licenses/by/4.0/deed.fr'),
            ),
          ],
        ),
      ]),
    );
  }
}
