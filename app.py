<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<meta name="theme-color" content="#080817">
<title>NEON BEAT PRO</title>

<style>
:root {
  --cyan:#00f5ff;
  --pink:#ff3d9a;
  --purple:#a855f7;
  --green:#00ffad;
  --bg:#080817;
  --panel:rgba(20,20,43,.88);
  --muted:#9999bd;
  --lane1:#ff4b91;
  --lane2:#22bfff;
  --lane3:#ae70ff;
  --lane4:#16e0a5;
}

* {
  box-sizing:border-box;
  user-select:none;
  -webkit-tap-highlight-color:transparent;
}

html {
  min-height:100%;
  background:var(--bg);
}

body {
  margin:0;
  min-height:100vh;
  color:#f7f7ff;
  font-family:Inter,"Pretendard","Noto Sans KR",Arial,sans-serif;
  background:radial-gradient(
    ellipse at 50% -10%,
    #29295d 0%,
    #11112b 38%,
    #080817 75%
  );
  overflow-x:hidden;
}

body::before {
  content:"";
  position:fixed;
  inset:0;
  pointer-events:none;
  opacity:.18;
  background-image:
    linear-gradient(rgba(0,245,255,.08) 1px,transparent 1px),
    linear-gradient(90deg,rgba(0,245,255,.08) 1px,transparent 1px);
  background-size:48px 48px;
  mask-image:linear-gradient(to bottom,black,transparent 88%);
}

button,select,input {
  font:inherit;
}

button {
  border:0;
  cursor:pointer;
}

button:focus-visible,
select:focus-visible,
input:focus-visible {
  outline:2px solid var(--cyan);
  outline-offset:3px;
}

header {
  position:relative;
  text-align:center;
  padding:34px 12px 22px;
}

.logo {
  font-size:clamp(29px,5vw,45px);
  font-weight:1000;
  letter-spacing:.24em;
  padding-left:.24em;
  color:var(--cyan);
  text-shadow:
    0 0 12px #00f5ff99,
    0 0 34px #00f5ff55;
}

.subtitle {
  color:#9b9bc4;
  letter-spacing:.34em;
  font-size:10px;
  margin-top:9px;
}

.container {
  position:relative;
  width:min(94%,960px);
  margin:12px auto 40px;
}

.screen {
  display:none;
  animation:screenIn .38s ease both;
}

.screen.active {
  display:block;
}

@keyframes screenIn {
  from {
    opacity:0;
    transform:translateY(8px);
  }
  to {
    opacity:1;
    transform:translateY(0);
  }
}

.panel {
  background:var(--panel);
  border:1px solid #44446d;
  border-radius:22px;
  padding:23px;
  margin-bottom:17px;
  box-shadow:
    0 18px 55px #0005,
    inset 0 1px #ffffff0d;
  backdrop-filter:blur(12px);
}

h2 {
  margin:0 0 17px;
  color:var(--cyan);
  font-size:15px;
  letter-spacing:.12em;
}

.section-title {
  color:#aaaad0;
  font-size:12px;
  letter-spacing:.16em;
  margin:22px 0 11px;
}

.song-list {
  display:grid;
  grid-template-columns:repeat(auto-fit,minmax(165px,1fr));
  gap:11px;
}

.song-card {
  min-height:112px;
  border:1px solid #45456b;
  border-radius:16px;
  padding:15px;
  text-align:left;
  color:white;
  background:linear-gradient(145deg,#272747,#19192f);
  transition:.2s ease;
}

.song-card:hover {
  transform:translateY(-3px);
  border-color:#8585bb;
}

.song-card.selected {
  border:1.5px solid var(--cyan);
  background:linear-gradient(145deg,#12394b,#202048);
  box-shadow:0 0 22px #00f5ff22;
}

.song-icon {
  font-size:25px;
  margin-bottom:10px;
}

.song-card strong {
  display:block;
  font-size:14px;
  margin-bottom:6px;
}

.song-card small {
  color:#a6a6c6;
  font-size:11px;
}

.song-card .tag {
  display:inline-block;
  margin-top:9px;
  color:var(--cyan);
  font-size:9px;
  letter-spacing:.1em;
}

input[type=file],
select,
input[type=number] {
  width:100%;
  padding:12px 13px;
  border:1px solid #49496f;
  border-radius:11px;
  background:#22223f;
  color:white;
}

input[type=file] {
  padding:10px;
  font-size:12px;
}

input[type=file]::file-selector-button {
  border:0;
  border-radius:8px;
  padding:8px 11px;
  margin-right:10px;
  background:#34345b;
  color:white;
  cursor:pointer;
}

.note-info {
  color:#9292b5;
  font-size:12px;
  line-height:1.75;
}

.settings {
  display:grid;
  grid-template-columns:repeat(auto-fit,minmax(170px,1fr));
  gap:14px;
}

.setting label {
  display:block;
  color:#aaaad0;
  font-size:12px;
  margin-bottom:8px;
}

.start-button {
  width:100%;
  margin-top:22px;
  padding:17px;
  border-radius:13px;
  font-size:16px;
  font-weight:900;
  letter-spacing:.12em;
  color:#080817;
  background:linear-gradient(
    100deg,
    var(--cyan),
    #8c65ff 58%,
    var(--pink)
  );
  box-shadow:0 8px 25px #00d9ff25;
  transition:.2s;
}

.start-button:hover {
  transform:translateY(-2px);
  filter:brightness(1.1);
  box-shadow:0 12px 32px #00d9ff35;
}

.start-button:disabled {
  opacity:.55;
  cursor:wait;
  transform:none;
}

.secondary {
  color:#f0f0ff;
  background:#303052;
  border:1px solid #505078;
  border-radius:11px;
  padding:12px 19px;
  font-weight:800;
  transition:.15s;
}

.secondary:hover {
  background:#41416c;
}

#recordList {
  display:grid;
  gap:7px;
}

.record-row {
  display:flex;
  justify-content:space-between;
  gap:12px;
  border-bottom:1px solid #ffffff12;
  padding:7px 2px;
}

.record-row span:last-child {
  color:var(--cyan);
  font-weight:800;
  font-variant-numeric:tabular-nums;
}

.game-top {
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  gap:9px;
  margin-bottom:12px;
}

.game-stat {
  text-align:center;
  padding:11px 8px;
  border-radius:13px;
  background:linear-gradient(145deg,#222242,#15152c);
  border:1px solid #414164;
  box-shadow:0 6px 20px #0003;
}

.game-stat small {
  display:block;
  color:#9999bd;
  font-size:10px;
  letter-spacing:.13em;
}

.game-stat strong {
  display:block;
  margin-top:5px;
  font-size:clamp(17px,3vw,22px);
  font-variant-numeric:tabular-nums;
}

#score {
  color:var(--cyan);
}

#combo {
  color:var(--pink);
}

#accuracy {
  color:var(--green);
}

.progress {
  width:100%;
  height:6px;
  margin:13px 0 15px;
  border-radius:20px;
  overflow:hidden;
  background:#272744;
}

#progressBar {
  width:0;
  height:100%;
  border-radius:20px;
  background:linear-gradient(
    90deg,
    var(--cyan),
    var(--purple),
    var(--pink)
  );
  box-shadow:0 0 12px #00f5ff99;
  transition:width .08s linear;
}

/* GAME FIELD */

#gameArea {
  position:relative;
  isolation:isolate;
  width:100%;
  max-width:590px;
  height:min(68vh,690px);
  min-height:440px;
  margin:auto;
  overflow:hidden;
  border:1px solid #50507d;
  border-radius:19px;
  background:linear-gradient(
    180deg,
    #11112b 0%,
    #101027 56%,
    #17152f 100%
  );
  box-shadow:
    0 0 0 1px #00f5ff12,
    0 0 42px #00eaff18,
    inset 0 0 65px #0008;
}

#gameArea::before {
  content:"";
  position:absolute;
  z-index:-1;
  inset:0;
  opacity:.45;
  background:repeating-linear-gradient(
    180deg,
    transparent 0 47px,
    #34345a 48px,
    #34345a 49px,
    transparent 50px
  );
  background-size:100% 50px;
  animation:scan 8s linear infinite;
}

@keyframes scan {
  to {
    background-position:0 200px;
  }
}

#lanes {
  position:absolute;
  inset:0;
  display:flex;
}

.lane {
  position:relative;
  flex:1;
  min-width:0;
  border-left:1px solid #ffffff16;
  overflow:hidden;
}

.lane:first-child {
  border-left:0;
}

.lane:nth-child(odd) {
  background:#ffffff04;
}

.lane::after {
  content:"";
  position:absolute;
  top:0;
  bottom:0;
  left:50%;
  width:1px;
  background:linear-gradient(
    180deg,
    transparent,
    #ffffff0b 20%,
    #ffffff0b 80%,
    transparent
  );
}

.lane.flash {
  background:linear-gradient(
    180deg,
    #ffffff22,
    transparent 58%
  );
}

/* NOTE */

.note {
  position:absolute;
  z-index:3;
  top:0;
  left:13%;
  width:74%;
  height:19px;
  border-radius:8px;
  border:1px solid #ffffff9c;
  box-shadow:
    0 0 9px currentColor,
    0 0 22px currentColor;
  will-change:transform;
  background:linear-gradient(
    180deg,
    #ffffffaa 0%,
    currentColor 35%,
    currentColor 100%
  );
}

.note::after {
  content:"";
  position:absolute;
  left:9%;
  right:9%;
  top:3px;
  height:2px;
  border-radius:4px;
  background:#ffffffb8;
}

/* HIT LINE */

.hit-line {
  position:absolute;
  z-index:4;
  left:0;
  right:0;
  bottom:105px;
  height:3px;
  background:var(--cyan);
  box-shadow:
    0 0 7px var(--cyan),
    0 0 18px #00f5ff9c;
  pointer-events:none;
}

.hit-line::before,
.hit-line::after {
  content:"";
  position:absolute;
  top:-4px;
  width:10px;
  height:11px;
  border-radius:3px;
  background:white;
  box-shadow:0 0 10px var(--cyan);
}

.hit-line::before {
  left:0;
}

.hit-line::after {
  right:0;
}

/* CONTROL KEYS */

#keys {
  position:absolute;
  z-index:5;
  left:0;
  right:0;
  bottom:11px;
  display:flex;
  gap:6px;
  padding:0 7px;
}

.key {
  flex:1;
  height:72px;
  display:flex;
  align-items:center;
  justify-content:center;
  border-radius:11px;
  color:white;
  font-size:23px;
  font-weight:1000;
  border:1px solid #ffffff55;
  box-shadow:
    inset 0 1px #ffffff30,
    0 5px 12px #0005;
  opacity:.9;
  transition:
    transform .07s,
    filter .07s,
    box-shadow .07s;
  touch-action:manipulation;
}

.key:nth-child(1) {
  background:linear-gradient(145deg,#f64c91,#9d2458);
}

.key:nth-child(2) {
  background:linear-gradient(145deg,#21baff,#17609c);
}

.key:nth-child(3) {
  background:linear-gradient(145deg,#aa67fa,#6233a2);
}

.key:nth-child(4) {
  background:linear-gradient(145deg,#13dba3,#087f68);
}

.key.pressed {
  transform:translateY(3px) scale(.97);
  filter:brightness(1.5);
  box-shadow:
    0 0 20px currentColor,
    inset 0 1px #ffffff70;
}

#judgement {
  position:absolute;
  z-index:7;
  left:0;
  right:0;
  bottom:192px;
  text-align:center;
  font-size:clamp(24px,5vw,34px);
  font-weight:1000;
  letter-spacing:.12em;
  pointer-events:none;
  text-shadow:
    0 0 10px currentColor,
    0 0 25px currentColor;
}

#judgement.pop {
  animation:judgePop .36s ease-out;
}

@keyframes judgePop {
  0% {
    transform:scale(.55);
    opacity:0;
  }
  35% {
    transform:scale(1.2);
    opacity:1;
  }
  100% {
    transform:scale(1);
    opacity:0;
  }
}

#gameOverlay {
  display:none;
  position:absolute;
  z-index:10;
  inset:0;
  align-items:center;
  justify-content:center;
  flex-direction:column;
  gap:9px;
  background:#080817d9;
  backdrop-filter:blur(8px);
  text-align:center;
}

#gameOverlay.visible {
  display:flex;
}

#gameOverlay strong {
  color:var(--cyan);
  font-size:clamp(32px,8vw,58px);
  letter-spacing:.12em;
  text-shadow:0 0 25px #00f5ff80;
}

#gameOverlay span {
  color:#b8b8d4;
  font-size:12px;
  letter-spacing:.1em;
}

.game-controls {
  display:flex;
  justify-content:center;
  flex-wrap:wrap;
  gap:10px;
  margin:14px 0 0;
}

/* RESULT */

#resultGrade {
  font-size:clamp(70px,14vw,100px);
  font-weight:1000;
  line-height:1.2;
  color:var(--cyan);
  text-shadow:
    0 0 18px #00f5ff99,
    0 0 45px #00f5ff55;
}

#resultSong {
  margin:7px 0 0;
  color:#b4b4d6;
  font-size:14px;
}

.result-grid {
  display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));
  gap:11px;
  margin:23px 0;
}

.result-box {
  padding:17px;
  border:1px solid #424264;
  border-radius:14px;
  background:linear-gradient(145deg,#252545,#1a1a32);
}

.result-box small {
  display:block;
  color:#a7a7c7;
  font-size:11px;
  margin-bottom:8px;
}

.result-box strong {
  font-size:clamp(20px,4vw,25px);
  font-variant-numeric:tabular-nums;
}

#resultDetails {
  color:#c7c7df;
  line-height:1.9;
  font-size:13px;
}

#resultDetails .result-highlight {
  color:var(--cyan);
  font-weight:800;
}

footer {
  position:relative;
  text-align:center;
  padding:22px 12px 30px;
  color:#666687;
  font-size:10px;
  letter-spacing:.16em;
}

@media(max-width:560px) {
  header {
    padding-top:25px;
  }

  .panel {
    padding:16px;
    border-radius:17px;
  }

  .game-top {
    grid-template-columns:repeat(2,minmax(0,1fr));
  }

  #gameArea {
    height:64vh;
    min-height:420px;
  }

  .key {
    height:65px;
  }

  .hit-line {
    bottom:98px;
  }

  #keys {
    bottom:9px;
  }

  #judgement {
    bottom:178px;
  }
}

@media(prefers-reduced-motion:reduce) {
  *,
  *::before,
  *::after {
    animation-duration:.01ms!important;
    animation-iteration-count:1!important;
    scroll-behavior:auto!important;
  }
}
</style>
</head>

<body>

<header>
  <div class="logo">NEON BEAT</div>
  <div class="subtitle">RHYTHM GAME EXPERIENCE</div>
</header>

<main class="container">

  <!-- MAIN MENU -->

  <section id="menuScreen" class="screen active">

    <div class="panel">
      <h2>♫ &nbsp; SELECT MUSIC</h2>

      <div class="section-title">기본 수록곡</div>
      <div class="song-list" id="songList"></div>

      <div class="section-title">나만의 음악 추가</div>

      <input type="file" id="musicUpload" accept="audio/*">

      <p class="note-info" id="uploadInfo">
        MP3, WAV 등 브라우저가 지원하는 오디오 파일을 선택하세요.
        업로드한 음악은 이 브라우저에서만 사용됩니다.
      </p>
    </div>

    <div class="panel">
      <h2>⚙ &nbsp; GAME SETTINGS</h2>

      <div class="settings">

        <div class="setting">
          <label for="difficulty">난이도</label>
          <select id="difficulty">
            <option value="easy">EASY</option>
            <option value="normal" selected>NORMAL</option>
            <option value="hard">HARD</option>
            <option value="expert">EXPERT</option>
          </select>
        </div>

        <div class="setting">
          <label for="duration">플레이 시간</label>
          <select id="duration">
            <option value="30">30초</option>
            <option value="60" selected>60초</option>
            <option value="90">90초</option>
            <option value="0">전체 곡</option>
          </select>
        </div>

        <div class="setting">
          <label for="noteSpeed">노트 속도</label>
          <select id="noteSpeed">
            <option value="0.8">느리게</option>
            <option value="1" selected>보통</option>
            <option value="1.3">빠르게</option>
            <option value="1.6">매우 빠르게</option>
          </select>
        </div>

        <div class="setting">
          <label for="customBpm">업로드 음악 BPM</label>
          <input
            id="customBpm"
            type="number"
            min="60"
            max="240"
            step="1"
            value="120"
          >
        </div>

      </div>

      <button class="start-button" id="startButton">
        GAME START &nbsp; ▶
      </button>
    </div>

    <div class="panel">
      <h2>🏆 &nbsp; MY RECORD</h2>
      <div id="recordList" class="note-info">
        아직 기록이 없습니다.
      </div>
    </div>

  </section>

  <!-- GAME SCREEN -->

  <section id="gameScreen" class="screen">

    <div class="game-top">

      <div class="game-stat">
        <small>SCORE</small>
        <strong id="score">0</strong>
      </div>

      <div class="game-stat">
        <small>COMBO</small>
        <strong id="combo">0</strong>
      </div>

      <div class="game-stat">
        <small>ACCURACY</small>
        <strong id="accuracy">100%</strong>
      </div>

      <div class="game-stat">
        <small>TIME LEFT</small>
        <strong id="time">0:00</strong>
      </div>

    </div>

    <div class="progress">
      <div id="progressBar"></div>
    </div>

    <div id="gameArea" aria-label="리듬 게임 플레이 영역">

      <div id="lanes">

        <div class="lane" data-lane="0"></div>
        <div class="lane" data-lane="1"></div>
        <div class="lane" data-lane="2"></div>
        <div class="lane" data-lane="3"></div>

      </div>

      <div id="judgement" aria-live="polite"></div>

      <div class="hit-line"></div>

      <div id="keys">

        <button class="key" type="button" data-lane="0">D</button>
        <button class="key" type="button" data-lane="1">F</button>
        <button class="key" type="button" data-lane="2">J</button>
        <button class="key" type="button" data-lane="3">K</button>

      </div>

      <div id="gameOverlay">

        <strong id="overlayTitle">PAUSED</strong>

        <span id="overlaySub">
          SPACE 또는 재개 버튼을 눌러 계속하기
        </span>

      </div>

    </div>

    <div class="game-controls">

      <button class="secondary" id="pauseButton">
        Ⅱ PAUSE
      </button>

      <button class="secondary" id="quitButton">
        EXIT
      </button>

    </div>

    <p class="note-info" style="text-align:center;margin-top:12px">
      키보드 D · F · J · K &nbsp; / &nbsp; SPACE 일시정지
    </p>

  </section>

  <!-- RESULT SCREEN -->

  <section id="resultScreen" class="screen">

    <div class="panel" style="text-align:center">

      <h2>RESULT</h2>

      <div id="resultGrade">A</div>

      <h3 id="resultSong">SONG</h3>

      <div class="result-grid">

        <div class="result-box">
          <small>최종 점수</small>
          <strong id="finalScore">0</strong>
        </div>

        <div class="result-box">
          <small>정확도</small>
          <strong id="finalAccuracy">0%</strong>
        </div>

        <div class="result-box">
          <small>최고 콤보</small>
          <strong id="finalCombo">0</strong>
        </div>

        <div class="result-box">
          <small>판정 횟수</small>
          <strong id="finalCount">0</strong>
        </div>

      </div>

      <div id="resultDetails"></div>

      <button class="start-button" id="againButton">
        다시 플레이
      </button>

      <button
        class="secondary"
        id="homeButton"
        style="width:100%;margin-top:10px"
      >
        메인 화면
      </button>

    </div>

  </section>

</main>

<footer>
  NEON BEAT PRO · RHYTHM EXPERIENCE
</footer>

<audio id="audio" preload="auto"></audio>

<script>
'use strict';

/* =========================================
   1. GAME DATA
========================================= */

// music 폴더 안에 실제 MP3 파일을 넣어야 기본곡 재생 가능

const SONGS = [

  {
    id:'slow',
    name:'Slow Motion',
    artist:'Exventry',
    bpm:80,
    icon:'🌙',
    src:'music/slow-motion.mp3'
  },

  {
    id:'freedom',
    name:'Freedom and Motivation',
    artist:'Bodleasons',
    bpm:110,
    icon:'🔥',
    src:'music/freedom.mp3'
  },

  {
    id:'background',
    name:'Background Music',
    artist:'Moodmode',
    bpm:120,
    icon:'🎧',
    src:'music/background.mp3'
  },

  {
    id:'electronic',
    name:'Instrumental Electronic',
    artist:'The Mountain',
    bpm:140,
    icon:'⚡',
    src:'music/electronic.mp3'
  },

  {
    id:'upbeat',
    name:'Upbeat Music',
    artist:'Delosound',
    bpm:150,
    icon:'🚀',
    src:'music/upbeat.mp3'
  }

];

const DIFFICULTY = {

  easy:{
    stepBeats:2,
    chordChance:0,
    offset:180,
    name:'EASY'
  },

  normal:{
    stepBeats:1,
    chordChance:0,
    offset:150,
    name:'NORMAL'
  },

  hard:{
    stepBeats:.5,
    chordChance:.18,
    offset:120,
    name:'HARD'
  },

  expert:{
    stepBeats:.5,
    chordChance:.42,
    offset:100,
    name:'EXPERT'
  }

};

const COLORS = [
  '#ff3d9a',
  '#00c8ff',
  '#a855f7',
  '#00ffad'
];

const $ = id => document.getElementById(id);

const audio = $('audio');
const gameArea = $('gameArea');

const lanes = [
  ...document.querySelectorAll('.lane')
];

const keys = [
  ...document.querySelectorAll('.key')
];

const keyMap = {
  d:0,
  f:1,
  j:2,
  k:3
};


/* =========================================
   2. GAME VARIABLES
========================================= */

let selectedSong = SONGS[0];
let customSong = null;

let notes = [];

let score = 0;
let combo = 0;
let maxCombo = 0;

let perfect = 0;
let great = 0;
let good = 0;
let miss = 0;

let running = false;
let paused = false;
let starting = false;

let duration = 60;
let noteSpeed = 1;
let difficulty = 'normal';

let animationId = null;

let travelTime = 1700;
let gameEndMs = 0;

let lastJudgementTimer = null;


/* =========================================
   3. SCREEN CONTROL
========================================= */

function showScreen(id) {

  document
    .querySelectorAll('.screen')
    .forEach(screen => {
      screen.classList.remove('active');
    });

  $(id).classList.add('active');

}


/* =========================================
   4. SONG SELECTION
========================================= */

function renderSongs() {

  const list = $('songList');

  list.replaceChildren();

  SONGS.forEach(song => {

    const card = document.createElement('button');

    card.type = 'button';

    card.className =
      'song-card' +
      (!customSong && selectedSong.id === song.id
        ? ' selected'
        : '');

    const icon = document.createElement('div');

    icon.className = 'song-icon';
    icon.textContent = song.icon;

    const title = document.createElement('strong');

    title.textContent = song.name;

    const meta = document.createElement('small');

    meta.textContent =
      `${song.artist} · BPM ${song.bpm}`;

    const tag = document.createElement('span');

    tag.className = 'tag';
    tag.textContent = 'NEON BEAT TRACK';

    card.append(
      icon,
      title,
      meta,
      tag
    );

    card.addEventListener('click', () => {

      if (customSong?.url) {
        URL.revokeObjectURL(customSong.url);
      }

      customSong = null;

      selectedSong = song;

      $('musicUpload').value = '';

      $('customBpm').value = song.bpm;

      $('uploadInfo').textContent =
        'MP3, WAV 등 브라우저가 지원하는 오디오 파일을 선택하세요.';

      renderSongs();

    });

    list.appendChild(card);

  });

}

$('customBpm').value = selectedSong.bpm;

renderSongs();


/* =========================================
   5. CUSTOM MUSIC UPLOAD
========================================= */

$('musicUpload').addEventListener('change', event => {

  const file = event.target.files?.[0];

  if (!file) return;

  const audioExtension =
    /\.(mp3|wav|ogg|m4a|aac|flac|webm)$/i.test(file.name);

  if (!file.type.startsWith('audio/') && !audioExtension) {

    alert('오디오 파일(MP3, WAV 등)을 선택해 주세요.');

    event.target.value = '';

    return;

  }

  if (customSong?.url) {
    URL.revokeObjectURL(customSong.url);
  }

  customSong = {
    name:file.name,
    url:URL.createObjectURL(file)
  };

  if (
    !$('customBpm').value ||
    Number($('customBpm').value) === selectedSong.bpm
  ) {
    $('customBpm').value = 120;
  }

  $('uploadInfo').textContent =
    `선택한 음악: ${file.name} · BPM을 음악에 맞게 설정하세요.`;

  document
    .querySelectorAll('.song-card')
    .forEach(card => {
      card.classList.remove('selected');
    });

});


/* =========================================
   6. RECORD SYSTEM
========================================= */

function getRecords() {

  try {

    const data = JSON.parse(
      localStorage.getItem('neonBeatRecords') || '{}'
    );

    return data &&
      typeof data === 'object' &&
      !Array.isArray(data)
      ? data
      : {};

  } catch (error) {

    return {};

  }

}

function saveRecord() {

  try {

    const records = getRecords();

    const id = customSong
      ? `custom_${customSong.name}`
      : selectedSong.id;

    const previous = Number(records[id]) || 0;

    if (score > previous) {
      records[id] = score;
    }

    localStorage.setItem(
      'neonBeatRecords',
      JSON.stringify(records)
    );

  } catch (error) {

    console.warn(
      '기록 저장을 사용할 수 없습니다.',
      error
    );

  }

}

function renderRecords() {

  const target = $('recordList');

  const entries = Object.entries(getRecords())
    .sort((a,b) => Number(b[1])-Number(a[1]))
    .slice(0,10);

  target.replaceChildren();

  if (!entries.length) {

    target.textContent = '아직 기록이 없습니다.';

    return;

  }

  entries.forEach(([name,value],index) => {

    const row = document.createElement('div');

    row.className = 'record-row';

    const label = document.createElement('span');

    label.textContent = `${index+1}. ${name}`;

    const points = document.createElement('span');

    points.textContent =
      `${Number(value).toLocaleString()}점`;

    row.append(label,points);

    target.appendChild(row);

  });

}

renderRecords();


/* =========================================
   7. AUDIO LOADING
========================================= */

function waitForAudioReady(timeoutMs = 12000) {

  return new Promise((resolve,reject) => {

    if (
      audio.readyState >= HTMLMediaElement.HAVE_FUTURE_DATA &&
      Number.isFinite(audio.duration)
    ) {
      resolve();
      return;
    }

    let settled = false;

    const cleanup = () => {

      clearTimeout(timer);

      audio.removeEventListener('canplay',onReady);

      audio.removeEventListener('error',onError);

    };

    const finish = (callback,value) => {

      if (settled) return;

      settled = true;

      cleanup();

      callback(value);

    };

    const onReady = () => finish(resolve);

    const onError = () => finish(
      reject,
      new Error(
        '오디오 파일을 불러오지 못했습니다. 파일 경로나 형식을 확인해 주세요.'
      )
    );

    const timer = setTimeout(() => {

      finish(
        reject,
        new Error(
          '음악을 불러오는 시간이 초과되었습니다.'
        )
      );

    },timeoutMs);

    audio.addEventListener(
      'canplay',
      onReady,
      {once:true}
    );

    audio.addEventListener(
      'error',
      onError,
      {once:true}
    );

    if (
      audio.readyState >= HTMLMediaElement.HAVE_FUTURE_DATA &&
      Number.isFinite(audio.duration)
    ) {
      finish(resolve);
    }

  });

}


/* =========================================
   8. RESET SYSTEM
========================================= */

function resetGameState() {

  notes.forEach(note => note.element?.remove());

  notes = [];

  score = 0;
  combo = 0;
  maxCombo = 0;

  perfect = 0;
  great = 0;
  good = 0;
  miss = 0;

  running = false;
  paused = false;

  if (animationId !== null) {
    cancelAnimationFrame(animationId);
  }

  animationId = null;

  keys.forEach(key => {
    key.classList.remove('pressed');
  });

  lanes.forEach(lane => {
    lane.classList.remove('flash');
  });

  $('pauseButton').textContent = 'Ⅱ PAUSE';

  $('gameOverlay').classList.remove('visible');

  $('judgement').textContent = '';

  $('judgement').classList.remove('pop');

  $('progressBar').style.width = '0%';

  updateStats();

}


/* =========================================
   9. GAME START
========================================= */

$('startButton').addEventListener(
  'click',
  startGame
);

async function startGame() {

  if (starting) return;

  starting = true;

  $('startButton').disabled = true;

  $('startButton').textContent = 'LOADING MUSIC...';

  resetGameState();

  difficulty = $('difficulty').value;

  duration = Number($('duration').value);

  noteSpeed = Number($('noteSpeed').value);

  travelTime = 1700 / noteSpeed;

  const bpmInput = Number($('customBpm').value);

  const bpm = customSong
    ? bpmInput
    : selectedSong.bpm;

  if (
    !Number.isFinite(bpm) ||
    bpm < 60 ||
    bpm > 240
  ) {

    alert('BPM은 60부터 240 사이의 숫자로 입력해 주세요.');

    restoreStartButton();

    return;

  }

  const source = customSong
    ? customSong.url
    : selectedSong.src;

  try {

    audio.pause();

    audio.removeAttribute('src');

    audio.load();

    audio.src = source;

    audio.load();

    await waitForAudioReady();

    audio.currentTime = 0;

    gameEndMs = duration === 0
      ? audio.duration * 1000
      : Math.min(
          duration * 1000,
          audio.duration * 1000
        );

    if (
      !Number.isFinite(gameEndMs) ||
      gameEndMs < 3000
    ) {
      throw new Error(
        '음악 길이가 너무 짧거나 길이를 확인할 수 없습니다.'
      );
    }

    createBeatMap(bpm,gameEndMs);

    showScreen('gameScreen');

    await audio.play();

    running = true;

    paused = false;

    updateStats();

    updateProgress();

    loop();

  } catch (error) {

    console.error('게임 시작 오류:',error);

    showScreen('menuScreen');

    alert(
      customSong
        ? `업로드한 음악을 재생할 수 없습니다.\n${error.message}`
        : `기본곡 파일을 찾을 수 없습니다.\n${selectedSong.src}\n${error.message}`
    );

  } finally {

    restoreStartButton();

  }

}

function restoreStartButton() {

  starting = false;

  $('startButton').disabled = false;

  $('startButton').textContent = 'GAME START  ▶';

}


/* =========================================
   10. NOTE GENERATION
========================================= */

/*
  핵심 변경점

  기존:
  노트가 아래에서 위로 이동하는 구조

  수정:
  노트가 화면 위에서 생성되고
  판정선을 향해 아래로 이동하는 구조

  time:
  노트를 눌러야 하는 음악 시간

  spawnAt:
  화면에 노트가 처음 나타나는 음악 시간

  travelTime:
  화면 상단에서 판정선까지 이동하는 데 걸리는 시간
*/

function createBeatMap(bpm,totalMs) {

  notes = [];

  const beatInterval = 60000 / bpm;

  const setting = DIFFICULTY[difficulty];

  const interval =
    beatInterval * setting.stepBeats;

  let previousLane = -1;

  const firstHitTime =
    Math.ceil((travelTime + 220) / interval) * interval;

  const lastSafeTime =
    totalMs - Math.max(500,setting.offset + 250);

  for (
    let time = firstHitTime;
    time <= lastSafeTime;
    time += interval
  ) {

    let lane = Math.floor(Math.random() * 4);

    if (lane === previousLane) {

      lane = (
        lane + 1 + Math.floor(Math.random() * 3)
      ) % 4;

    }

    previousLane = lane;

    notes.push({

      time:time,

      spawnAt:time-travelTime,

      lane:lane,

      hit:false,

      missed:false,

      element:null

    });

    if (
      setting.chordChance > 0 &&
      Math.random() < setting.chordChance
    ) {

      const secondLane = (lane+2)%4;

      notes.push({

        time:time,

        spawnAt:time-travelTime,

        lane:secondLane,

        hit:false,

        missed:false,

        element:null

      });

    }

  }

  notes.sort((a,b) => a.time-b.time);

}


/* =========================================
   11. HIT LINE POSITION
========================================= */

function getHitLineTargetTop() {

  const noteHeight = 19;

  const laneRect =
    lanes[0].getBoundingClientRect();

  const lineRect =
    document
      .querySelector('.hit-line')
      .getBoundingClientRect();

  return Math.max(
    0,
    lineRect.top -
    laneRect.top +
    lineRect.height/2 -
    noteHeight/2
  );

}


/* =========================================
   12. NOTE CREATION
========================================= */

function spawnNote(note) {

  if (note.element) return;

  const element = document.createElement('div');

  element.className = 'note';

  element.style.color = COLORS[note.lane];

  element.style.background =
    `linear-gradient(
      180deg,
      #ffffffb8 0%,
      ${COLORS[note.lane]} 38%,
      ${COLORS[note.lane]} 100%
    )`;

  lanes[note.lane].appendChild(element);

  note.element = element;

}

function removeNote(note) {

  if (note.element) {

    note.element.remove();

    note.element = null;

  }

}


/* =========================================
   13. MAIN GAME LOOP
========================================= */

function loop() {

  if (!running || paused) return;

  const currentTime = audio.currentTime * 1000;

  const targetTop = getHitLineTargetTop();

  const setting = DIFFICULTY[difficulty];

  for (const note of notes) {

    if (note.hit || note.missed) continue;

    const remaining = note.time-currentTime;

    // 판정 시점을 지나면 MISS

    if (remaining < -setting.offset) {

      note.missed = true;

      miss++;

      combo = 0;

      removeNote(note);

      showJudgement(
        'MISS',
        '#ff4968'
      );

      continue;

    }

    // 노트가 생성될 시간에 도달하면 화면에 생성

    if (currentTime >= note.spawnAt) {

      spawnNote(note);

      /*
        핵심 이동 공식

        progress = 노트의 이동 진행률

        0 = 화면 맨 위

        1 = 판정선 위치

        시간이 증가할수록 y가 증가하므로
        노트가 위에서 아래로 떨어짐
      */

      const progress = Math.min(
        1,
        Math.max(
          0,
          (currentTime-note.spawnAt)/travelTime
        )
      );

      const y = progress*targetTop;

      note.element.style.transform =
        `translate3d(0, ${y.toFixed(2)}px, 0)`;

    }

  }

  updateStats();

  updateProgress();

  if (
    audio.ended ||
    currentTime >= gameEndMs
  ) {

    finishGame();

    return;

  }

  animationId = requestAnimationFrame(loop);

}


/* =========================================
   14. NOTE JUDGEMENT
========================================= */

function hit(lane) {

  if (!running || paused) return;

  const currentTime = audio.currentTime*1000;

  const windowMs =
    DIFFICULTY[difficulty].offset;

  let target = null;

  let bestDifference = Infinity;

  for (const note of notes) {

    if (
      note.hit ||
      note.missed ||
      note.lane !== lane
    ) {
      continue;
    }

    const difference =
      Math.abs(note.time-currentTime);

    if (difference < bestDifference) {

      bestDifference = difference;

      target = note;

    }

  }

  if (
    !target ||
    bestDifference > windowMs
  ) {

    combo = 0;

    showJudgement(
      'EMPTY',
      '#ff4968'
    );

    updateStats();

    return;

  }

  target.hit = true;

  // PERFECT

  if (bestDifference <= 45) {

    perfect++;

    score += 300;

    showJudgement(
      'PERFECT',
      '#00f5ff'
    );

  }

  // GREAT

  else if (bestDifference <= 90) {

    great++;

    score += 200;

    showJudgement(
      'GREAT',
      '#00ffad'
    );

  }

  // GOOD

  else {

    good++;

    score += 100;

    showJudgement(
      'GOOD',
      '#ffd166'
    );

  }

  combo++;

  maxCombo = Math.max(
    maxCombo,
    combo
  );

  removeNote(target);

  lanes[lane].classList.add('flash');

  setTimeout(() => {

    lanes[lane].classList.remove('flash');

  },90);

  updateStats();

}


/* =========================================
   15. JUDGEMENT EFFECT
========================================= */

function showJudgement(label,color) {

  const element = $('judgement');

  element.textContent = label;

  element.style.color = color;

  element.classList.remove('pop');

  void element.offsetWidth;

  element.classList.add('pop');

  if (lastJudgementTimer) {
    clearTimeout(lastJudgementTimer);
  }

  lastJudgementTimer = setTimeout(() => {

    element.classList.remove('pop');

  },400);

}


/* =========================================
   16. ACCURACY AND SCORE
========================================= */

function getAccuracy() {

  const total =
    perfect + great + good + miss;

  return total === 0
    ? 100
    : (
        perfect*100 +
        great*70 +
        good*40
      ) / (total*100) * 100;

}

function updateStats() {

  $('score').textContent =
    score.toLocaleString();

  $('combo').textContent =
    combo.toLocaleString();

  $('accuracy').textContent =
    `${getAccuracy().toFixed(1)}%`;

}


/* =========================================
   17. PROGRESS BAR
========================================= */

function updateProgress() {

  const current = audio.currentTime || 0;

  const total = gameEndMs/1000;

  const percent = total > 0
    ? Math.min(100,current/total*100)
    : 0;

  $('progressBar').style.width =
    `${percent}%`;

  const remaining = Math.max(
    0,
    total-current
  );

  $('time').textContent =
    `${Math.floor(remaining/60)}:${String(
      Math.floor(remaining%60)
    ).padStart(2,'0')}`;

}


/* =========================================
   18. KEYBOARD CONTROL
========================================= */

function setKeyPressed(lane,pressed) {

  if (!keys[lane]) return;

  keys[lane].classList.toggle(
    'pressed',
    pressed
  );

}

document.addEventListener('keydown',event => {

  if (event.repeat) return;

  const active = document.activeElement;

  if (
    active &&
    ['INPUT','SELECT','TEXTAREA'].includes(active.tagName)
  ) {
    return;
  }

  const key = event.key.toLowerCase();

  if (
    Object.prototype.hasOwnProperty.call(
      keyMap,
      key
    )
  ) {

    const lane = keyMap[key];

    hit(lane);

    setKeyPressed(lane,true);

  }

  if (
    event.code === 'Space' &&
    $('gameScreen').classList.contains('active')
  ) {

    event.preventDefault();

    togglePause();

  }

});

document.addEventListener('keyup',event => {

  const key = event.key.toLowerCase();

  if (
    Object.prototype.hasOwnProperty.call(
      keyMap,
      key
    )
  ) {

    setKeyPressed(
      keyMap[key],
      false
    );

  }

});


/* =========================================
   19. TOUCH CONTROL
========================================= */

keys.forEach((key,index) => {

  key.addEventListener('pointerdown',event => {

    event.preventDefault();

    hit(index);

    setKeyPressed(index,true);

  });

  [
    'pointerup',
    'pointercancel',
    'pointerleave'
  ].forEach(type => {

    key.addEventListener(type,() => {

      setKeyPressed(index,false);

    });

  });

});


/* =========================================
   20. PAUSE AND RESUME
========================================= */

$('pauseButton').addEventListener(
  'click',
  togglePause
);

async function togglePause() {

  if (!running) return;

  if (!paused) {

    paused = true;

    audio.pause();

    if (animationId !== null) {

      cancelAnimationFrame(animationId);

    }

    animationId = null;

    $('pauseButton').textContent =
      '▶ RESUME';

    $('overlayTitle').textContent =
      'PAUSED';

    $('overlaySub').textContent =
      'SPACE 또는 재개 버튼을 눌러 계속하기';

    $('gameOverlay').classList.add('visible');

  } else {

    try {

      await audio.play();

      paused = false;

      $('pauseButton').textContent =
        'Ⅱ PAUSE';

      $('gameOverlay').classList.remove('visible');

      loop();

    } catch (error) {

      alert(
        '음악을 다시 재생하지 못했습니다. 브라우저의 오디오 설정을 확인해 주세요.'
      );

    }

  }

}


/* =========================================
   21. EXIT GAME
========================================= */

$('quitButton').addEventListener('click',() => {

  if (
    confirm('게임을 종료하고 메인 화면으로 돌아갈까요?')
  ) {

    stopToMenu();

  }

});

function stopToMenu() {

  running = false;

  paused = false;

  if (animationId !== null) {

    cancelAnimationFrame(animationId);

  }

  animationId = null;

  audio.pause();

  audio.currentTime = 0;

  resetGameState();

  showScreen('menuScreen');

  renderRecords();

}


/* =========================================
   22. GAME RESULT
========================================= */

function finishGame() {

  if (!running) return;

  running = false;

  paused = false;

  if (animationId !== null) {

    cancelAnimationFrame(animationId);

  }

  animationId = null;

  audio.pause();

  notes.forEach(removeNote);

  const total =
    perfect + great + good + miss;

  const accuracy =
    total === 0
      ? 0
      : getAccuracy();

  let grade = 'F';

  if (accuracy >= 98) {
    grade = 'S';
  }

  else if (accuracy >= 93) {
    grade = 'A';
  }

  else if (accuracy >= 85) {
    grade = 'B';
  }

  else if (accuracy >= 75) {
    grade = 'C';
  }

  else if (accuracy >= 60) {
    grade = 'D';
  }

  $('resultGrade').textContent = grade;

  $('resultSong').textContent =
    customSong
      ? customSong.name
      : selectedSong.name;

  $('finalScore').textContent =
    score.toLocaleString();

  $('finalAccuracy').textContent =
    `${accuracy.toFixed(1)}%`;

  $('finalCombo').textContent =
    maxCombo.toLocaleString();

  $('finalCount').textContent =
    total.toLocaleString();

  $('resultDetails').innerHTML = `

    <p>
      PERFECT :
      <span class="result-highlight">${perfect}</span>
    </p>

    <p>
      GREAT :
      <span class="result-highlight">${great}</span>
    </p>

    <p>
      GOOD :
      <span class="result-highlight">${good}</span>
    </p>

    <p>
      MISS :
      <span class="result-highlight">${miss}</span>
    </p>

    <p>
      난이도 :
      ${DIFFICULTY[difficulty].name}
    </p>

  `;

  saveRecord();

  renderRecords();

  showScreen('resultScreen');

}


/* =========================================
   23. BUTTON CONNECTIONS
========================================= */

$('againButton').addEventListener(
  'click',
  startGame
);

$('homeButton').addEventListener(
  'click',
  stopToMenu
);


/* =========================================
   24. TAB SWITCH PROTECTION
========================================= */

document.addEventListener('visibilitychange',() => {

  if (
    document.hidden &&
    running &&
    !paused
  ) {

    togglePause();

  }

});


/* =========================================
   25. RESOURCE CLEANUP
========================================= */

window.addEventListener('beforeunload',() => {

  if (customSong?.url) {

    URL.revokeObjectURL(customSong.url);

  }

});

</script>

</body>
</html>
