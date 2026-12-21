# Родове дерево

Однофайловий вебзастосунок (Firebase Auth + Firestore, хостинг Netlify).

- **index.html** — увесь застосунок: головна сторінка, хмарний архів, дерево.
  Окрема сторінка дерева відкривається за адресою `/tree` — це той самий `index.html` (див. `_redirects`).
- **_redirects** — правила Netlify: `/tree` і `/tree.html` віддають `index.html`.
- **firestore.rules** — правила доступу Firestore: архів `familyTrees/{uid}` і фото
  `familyTrees/{uid}/photos/{memberId}` доступні лише обліковому запису власника.
  Публікуються вручну: Firebase Console → Firestore Database → Rules (або `firebase deploy --only firestore:rules`).

## Дані
- `familyTrees/{uid}` — текст дерева (покоління, люди, хроніка...) + поле `version` для захисту від одночасного редагування.
- `familyTrees/{uid}/photos/{memberId}` — портрет і до 3 світлин людини (кожен документ до ~900 КБ).
