# Картинки ретро-виглядів

Корпуси, клавіші та деталі меню в `assets/retro/` — це рендери 3D-сцен (Blender, Cycles). Тут лежать самі сцени.

- `layout.json` — розміщення всіх деталей у пікселях сторінки. Ті самі числа записані в `LAY` в `index.html`: змінюєш тут — зміни й там.
- `tex.py` — текстури (дерево, тканина, метал, шкали) → `tex/`.
- `scene.py` + `sk_box.py`, `sk_wood.py`, `sk_deck.py`, `sk_flip.py`, `sk_noir.py` (чорний варіант `flip`, розміри спільні), `sk_dial.py`, `sk_dialb.py` (стрілочний, білий і чорний; циферблат малює `dialtex.py`), `sk_nixie.py` (лампи; форми цифр — `dig.py`), `sk_board.py` (вокзальне табло) — корпуси; `ui.py` — рамки, клавіші й перемикачі меню; `lib3.py` — спільне; `flap.py` — рахує кадри падіння картки для CSS.
- `glow.py` — запалені цифри ламп: рендер лампи з цифрою мінус темна, разом з ореолом (команди — у файлі).
- `post.py` — перетворює `out/` на готові файли в `assets/retro/`.

```sh
pip install bpy numpy scipy pillow imagequant opencv-python-headless
# карти освітлення (CC0): *.exr з пакета @pmndrs/assets скопіювати в assets_dl/
python tex.py
python scene.py box land up 2 64 -F     # вигляд: box|wood|deck|flip|noir|dial|dialb|nixie|board, екран: land|port — планшет; phone (високий), mini (короткий), wide (горизонтальний) — телефон, для них масштаб 2.5
python scene.py box land dn 2 64 -F     # ті самі клавіші натиснутими
python ui.py box
python post.py -F            # усі вигляди; python post.py -F flip — лише один
```
