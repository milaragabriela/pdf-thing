// Background music: start the <audio id="song"> at START_AT seconds, as soon as the
// browser allows. Browsers block sound until the visitor interacts with the page, so if
// autoplay is refused, start on the first tap, click or key press anywhere
// (including the book button). When the track ends it goes back to START_AT and plays again.
const START_AT = 9; // seconds
const song = document.getElementById('song');

// iPhone (Safari 17+): treat this as music, so it plays even with the silent switch on.
if (navigator.audioSession) navigator.audioSession.type = 'playback';

function rewind() {
  song.currentTime = START_AT;
}

if (song.readyState >= 1) rewind();
else song.addEventListener('loadedmetadata', rewind, { once: true });

song.addEventListener('ended', () => {
  rewind();
  song.play();
});

// Phones only allow sound from a completed tap (finger lifted), not from the finger
// touching down, so listen for those events too. Keep listening until playback
// actually starts, in case an early attempt is refused.
const unlockEvents = ['click', 'touchend', 'pointerup', 'keydown'];

function stopListening() {
  unlockEvents.forEach((type) => document.removeEventListener(type, unlock, true));
}

function unlock() {
  if (!song.paused) return stopListening();
  if (song.readyState === 0) song.load(); // phones often skip preloading until asked
  song.play().then(stopListening).catch(() => {});
}

song.play().catch(() => {
  unlockEvents.forEach((type) => document.addEventListener(type, unlock, true));
});

// Phones pause audio when the page goes to the background (e.g. while the book is
// open in another tab). Pick the music back up when the visitor returns, unless they
// had paused it themselves.
let pausedByUser = false;
song.addEventListener('pause', () => {
  if (document.visibilityState === 'visible' && !song.ended) pausedByUser = true;
});
song.addEventListener('play', () => {
  pausedByUser = false;
});
document.addEventListener('visibilitychange', () => {
  if (document.visibilityState === 'visible' && song.paused && !pausedByUser && song.played.length > 0) {
    song.play().catch(() => {});
  }
});
