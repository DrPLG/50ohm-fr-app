import 'package:flutter/material.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:settings_ui/settings_ui.dart';

import 'package:fuenfzigohm/constants.dart';
import 'package:fuenfzigohm/custom_libs/url_launcher.dart';

class AboutAppPage extends StatelessWidget {
  const AboutAppPage({super.key});

  static const _margin = EdgeInsetsDirectional.all(8);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('À propos')),
      body: FutureBuilder<PackageInfo>(
        future: PackageInfo.fromPlatform(),
        builder: (context, snapshot) {
          final info = snapshot.data;
          return SettingsList(sections: [
            SettingsSection(
              margin: _margin,
              title: const Text(appName),
              tiles: [
                SettingsTile(
                  leading: const Icon(Icons.info_outline),
                  title: Text(info == null ? 'Version' : 'Version ${info.version}'),
                  description: const Text(
                      'Préparation à l’examen radioamateur français. '
                      'Application non officielle : elle n’est éditée ni par '
                      'l’ANFR ni par le DARC.'),
                ),
                SettingsTile(
                  leading: const Icon(Icons.lock_outline),
                  title: const Text('Vos données'),
                  description: const Text(
                      'Vos réponses restent sur votre téléphone. '
                      'L’application n’envoie rien et fonctionne hors '
                      'connexion.'),
                ),
              ],
            ),
            SettingsSection(
              margin: _margin,
              title: const Text('Origine'),
              tiles: [
                SettingsTile(
                  leading: const Icon(Icons.code),
                  title: const Text('Application 50ohm-pocket du DARC e. V.'),
                  description: const Text(
                      'Konrad Gralher (DK7ON), Felix Pfannkuch (DO6FP), '
                      'Matthias Jung (DL9MJ) et tous les contributeurs. '
                      'Adaptée ici à l’examen français, sous licence '
                      'GNU GPL version 3.'),
                  onPressed: (_) => launchExternalURL(
                      'https://github.com/DARC-e-V/50ohm-pocket'),
                ),
                SettingsTile(
                  leading: const Icon(Icons.source_outlined),
                  title: const Text('Code source de cette application'),
                  description: const Text('github.com/DrPLG/50ohm-fr-app'),
                  onPressed: (_) => launchExternalURL(sourceCodeUrl),
                ),
                SettingsTile(
                  leading: const Icon(Icons.translate),
                  title: const Text('Traduction 50ohm-fr'),
                  description: const Text(
                      'Questions et cours traduits par F4JWI, sous licence '
                      'CC BY 4.0.'),
                  onPressed: (_) =>
                      launchExternalURL('https://github.com/DrPLG/50ohm-fr'),
                ),
              ],
            ),
            SettingsSection(
              margin: _margin,
              title: const Text('Licences'),
              tiles: [
                SettingsTile.navigation(
                  leading: const Icon(Icons.assignment),
                  title: const Text('Sources des questions'),
                  onPressed: (context) => Navigator.of(context)
                      .pushNamed('/questionsLicenseNotice'),
                ),
                SettingsTile.navigation(
                  leading: const Icon(Icons.attribution),
                  title: const Text('Licences des bibliothèques'),
                  onPressed: (context) =>
                      Navigator.of(context).pushNamed('/appPackages'),
                ),
              ],
            ),
          ]);
        },
      ),
    );
  }
}
