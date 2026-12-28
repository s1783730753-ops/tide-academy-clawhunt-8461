# Acceptance rubric / 验收表
Each criterion: YES only when every listed observation is satisfied; otherwise NO. No partial credit is needed. / 每条条件均满足才判 YES，否则 NO。独立打开参考实现并执行测试，不以自述替代。
| ID | Dimension | Binary condition / 二元条件 | Evidence / 验证 |
|---|---|---|---|
| V01 | Visual | At 1440px desktop layout clearly has fixed navy navigation, teal hero, three readable stats and three-column card catalog; visual hierarchy follows supplied tokens and mockup. / 清晰的深色导航、青色主视觉、三统计和三列卡片。 | Render screenshot, compare design reference. |
| V02 | Visual + accessibility | At 320 and 390px, no document horizontal scroll; controls usable; card single column; workspace stacks; keyboard focus visibly outlined. / 320及390宽无页面横滚，交互可用、焦点清楚。 | Browser viewport test + screenshots. |
| F01 | Functional | 12 unique courses across three categories, case-insensitive search Chinese/English matches title/description; combined category/status/saved filters work; zero-match state and clear work. / 数据与组合筛选正确。 | Browser + logic tests. |
| F02 | Functional | Open course, read lessons, mark lesson; repeating mark never increments twice; resume opens first unfinished; four content sections each course. / 完成幂等、续学定位正确。 | Browser + logic tests. |
| F03 | Functional | 5 questions each with four choices, submission disabled until all selected; submitted result correct count /5; retry preserves best and shows right answer. / 测验完整提交门槛、计分及最佳成绩正确。 | Browser + logic tests. |
| Q01 | Quantitative | Initial 0/48, marking all 4 lessons in one course yields 4/48; score 3/5 locks; score 4/5 unlocks; 5/5 before 4 lessons stays locked; certificate count exactly 1 after first valid unlock. / 数值和双条件达标准确。 | Browser + deterministic logic tests. |
| F04 | Functional | Reload persists bookmarks, completion, best, language; cancel reset preserves data; confirmed reset clears all learning records and retains language. / 重载保留数据，双重确认清空。 | Browser test with isolated localStorage. |
| F05 | Functional | Chinese and English labels, course content and questions switch instantly; no server/no network; usable offline from index.html. / 双语和离线。 | Browser offline route + screenshots. |
| P01 | Package | 01-brief, 02-input, 03-reference, 04-rubric all present; reference code runs as static files; licensing covers training, evaluation, adaptation; hash manifest and real evidence. / 四件材料、可追溯权利和证据齐全。 | Fresh checkout + manifest. |

**Platform mapping / 平台映射:** criteria 1 P01; 2 V01/V02/F01–F05/Q01; 3 V01/V02/F01–F05/Q01; 4 P01; 5 course-learning-specific original materials, no reuse of Tide Lighthouse or Polar Archive.
