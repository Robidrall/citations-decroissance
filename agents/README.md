# Agent de collecte automatisée — Citations décroissance

Ce script est conçu pour être piloté par des agents IA (CrewAI, AutoGen, LangGraph, ou simples appels LLM).

## Architecture agent recommandée

1. **Agent Chercheur** : Interroge le web (Google, Brave, ou outils comme les miens) avec des requêtes ciblées.
2. **Agent Extracteur** : Extrait les citations exactes + sources depuis les pages.
3. **Agent Vérificateur** : Confirme la source primaire et le contexte.
4. **Agent Formateur** : Génère le Markdown standardisé.
5. **Agent Git** : Commit et push (optionnel, avec token).

## Utilisation

```bash
python agents/collector.py --query "décroissance moins d'enfants" --category demographie
```

Le script peut être étendu avec des clés API (SerpAPI, Tavily, etc.) pour une vraie autonomie.
