# elssen

(주)엘센 공식 홈페이지 (정적 사이트, GitHub Pages 배포용)

## 구성

```
index.html      한 페이지짜리 홈페이지 (HTML·CSS·JS 한 파일)
img/            제품 사진, 로고, 파비콘
.nojekyll       GitHub Pages가 파일을 그대로 서빙하도록 하는 빈 파일
```

빌드 과정은 없습니다. `index.html`을 브라우저로 열면 바로 보입니다.

## GitHub Pages 켜기

1. 저장소 Settings → Pages
2. Source: **Deploy from a branch**
3. Branch: `main` / 폴더: `/ (root)` → Save
4. 1~2분 뒤 `https://psjdavid.github.io/elssen/` 에서 확인

## elssen.com 연결 (도메인 정보 확보 후)

1. 저장소 루트에 `CNAME` 파일을 만들고 한 줄로 `elssen.com` 입력
2. 도메인 업체(DNS) 설정
   - `A` 레코드 4개: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `www` → `CNAME` → `psjdavid.github.io`
3. Settings → Pages → Custom domain에 `elssen.com` 입력, **Enforce HTTPS** 체크

## 공개 전 확인할 것

- [ ] 대표 인사말 문안 (현재 초안, 페이지에 "초안" 표시 있음 → 확정 후 표시 삭제)
- [ ] 개인정보 보호책임자 성명
- [ ] 문의 폼 연결 (지금은 메일 앱으로 넘기는 방식 → Formspree 등 연결 예정)
- [ ] 환경케어 제품 3종 사진
- [ ] 영어·중국어·일본어 페이지 (한국어 문안 확정 후)
