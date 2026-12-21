# frontender-man

## Журнал рішень власника (читати першим)

Єдиний журнал рішень — таблиця `men.decisions` у Supabase (проєкт `zbtarihbbypdavhpaall`). Рішення власника не лежать у чатах чи окремих файлах.

1. **Першим кроком кожної сесії** прочитай чинні рішення: `select id, decided_on, decision, source from men.decisions where status = 'active' order by decided_on nulls first;`. Не питай власника про те, що там уже є. Якщо доступу до бази нема, читай дзеркало `DECISIONS.md` і скажи про відсутність доступу.
2. **Нове рішення власника записує той, хто його почув**, у цій же сесії: `insert into men.decisions(id, kind, decided_on, decision, decided_by, recorded_by, source, supersedes, note)`. Поля: `kind` — `decision` або `change`; `decided_by` — `owner`, `gpt`, `claude`, `thread` або `men`; `recorded_by` — хто записав; `source` — де сказано (повідомлення, файл, картка). Слова власника не підмінюй своїми припущеннями.
3. **Заміну лише з посиланням.** Не стирай старе: став старому `status = 'superseded'` і `superseded_by` нового id. Суперечність між двома чинними записами не вирішуй сам, а винеси власнику списком.
4. `DECISIONS.md` — автоматична копія журналу, вручну його не правь.
