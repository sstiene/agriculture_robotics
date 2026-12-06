/* Kursangaben für den gemeinsamen Motor (kapitelNN/widgets.js): KI-Tutor, Lernsession, Feedback.
 * Das ist die einzige kursspezifische JavaScript-Datei – widgets.js ist in allen Vorlesungen identisch.
 * Geladen von index.html und kapitelNN/widgets.html (vor widgets.js). Nach Änderungen alle Kapitel neu rendern
 * (das Lernskript bettet die Datei ein).
 */
window.KURS = {
  id: 'agriculture_robotics',                              // = Repository-Name; Präfix für Lernsessions im Browser
  repo: 'https://github.com/sstiene/agriculture_robotics', // Feedback-Issues, Link zur Tutor-Anleitung
  url: 'https://sstiene.github.io/agriculture_robotics/',  // veröffentlichte Seite (auch für tools/downloads.py)
  titel: { de: "Agrarrobotik", en: "Agricultural Robotics" },
  art: { de: "Vorlesung", en: "lecture" },              // Art der Veranstaltung …
  artGen: { de: "der Vorlesung", en: "the lecture" },   // … im Genitiv bzw. mit Artikel …
  artZu: { de: "zur Vorlesung", en: "about the lecture" }, // … und mit „zu“ (nur DE genutzt)
  niveau: { de: "Bachelor-Niveau", en: "bachelor level" },
  kontext: { de: "Studiengang mit Agrar-Bezug", en: "programme with an agricultural focus" },
  beispiel: { de: "Gib mir ein Beispiel aus dem Obst- oder Gartenbau.", en: "Give me an example from fruit growing or horticulture." },
  thema: { de: "zur Navigation zwischen Baumreihen", en: "on navigating between tree rows" },          // Beispiel „Zeig mir die Folie …“
  themaWo: { de: "Wo wird die Navigation zwischen Baumreihen erklärt?", en: "Where is navigation between tree rows explained?" }
};
