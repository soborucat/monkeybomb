# 🐒💣 Monkey Bomb

두 마리 원숭이가 폭탄을 던지며 주고 받는 랜덤 타이머 PWA!

## 기능

- 🎯 **랜덤 타이머** — 최소/최대 초 범위 설정, 그 안에서 무작위 폭발
- 🐒 **원숭이 애니메이션** — Canvas로 그려진 두 원숭이가 폭탄을 던지며 패스
- 💣 **폭탄 그래픽** — 도화선 불씨 애니메이션, 날아가는 호 궤적
- 💥 **폭발 이펙트** — 파티클 폭발 + Web Audio API 폭발음
- 😱 **놀란 원숭이** — 폭발 후 겁먹은 표정과 땀방울
- 📱 **PWA** — 크롬/사파리에서 홈 화면/데스크탑에 설치 가능

## 사용 방법

1. **최소/최대 슬라이더**로 폭발 범위 설정 (0~300초)
2. **🔥 점화!** 버튼 클릭
3. 원숭이들이 폭탄을 던지다가 랜덤 시간에 💥 폭발!
4. 화면을 터치하면 초기화

## 로컬 실행

```bash
python3 -m http.server 3000 --directory public
# → http://localhost:3000
```

## Vercel 배포

```bash
# 방법 1: CLI
npm i -g vercel
vercel --prod

# 방법 2: GitHub 연동
# vercel.com → New Project → 저장소 선택 → Root Directory: public
```

## PWA 설치

| 환경 | 방법 |
|------|------|
| Chrome (PC) | 주소창 오른쪽 설치 아이콘(⊕) |
| Android Chrome | 메뉴 → 홈 화면에 추가 |
| iOS Safari | 공유 → 홈 화면에 추가 |

## 파일 구조

```
monkey-bomb/
├── public/
│   ├── index.html    # 앱 전체
│   ├── manifest.json # PWA 설정
│   ├── sw.js         # Service Worker
│   ├── icon-192.png
│   └── icon-512.png
├── vercel.json
└── README.md
```

## 라이선스

MIT
