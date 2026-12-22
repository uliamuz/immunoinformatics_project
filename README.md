# immunoinformatics_project
Проект по иммуноинформатике
## Подготовка данных
Последовательности четырёх белков вируса SFTSV (Dabie bandavirus) были получены из базы GenBank (NCBI) по идентификаторам, указанным в статье Tao et al. (BMC Infectious Diseases, 2024):
| белок | GenBank ID |
| --- | --- |
| Glycoprotein (GP) | AWW14922.1 |
| Nucleoprotein (NP) | AVM39051.1 |
| RNA-dependent RNA polymerase (RdRp) | AWW14921.1 |
| Non-structural protein (NSs) | AVM39050.1 |

Для каждого белка был создан отдельный файл в формате FASTA с АК последовательностью (они находятся в папке 01_sequences)
1. GP.fasta
2. RdRp.fasta
3. NP.fasta
4. NSs.fasta
Все последующие шаги выполнялись строго по пайплайну статьи Tao et al. (2024), с фиксацией версий онлайн-инструментов и параметров (порогов), указанных в методах статьи. Для дальнейших шагов данные были сохранены в соответствующих
папках
- 02_CTL — результаты скрининга CTL-эпитопов (NetCTL, IEDB MHC-I, Immunogenicity, ToxinPred, AllerTOP, VaxiJen/VaxiGen);
- 03_HTL — результаты скрининга HTL-эпитопов (IEDB MHC-II, IFNepitope, IL4Pred, IL10Pred, ToxinPred, AllerCatPro, VaxiJen/VaxiGen);
## Скрининг CTL-эпитопов
Для каждого из четырёх белков (GP, NP, NSs, RdRp) проведён первичный скрининг CTL-эпитопов через NetCTL 1.2, использованы все 12 HLA-супертипов (A1, A2, A3, A24, A26, B7, B8, B27, B39, B44, B58, B62);порог предсказания (Threshold for epitope identification) установлен 1.0;веса C-terminal cleavage (0.15) и TAP transport efficiency (0.05) оставлены по умолчанию;отобраны пептиды, помеченные <-E (предсказанные эпитопы).

Результаты сохранены по каждому белку и супертипу; затем выполнена сводка всех строк с <-E в единый лист название белка_epitopes (для каждого белка отдельная таблица с одинаковыми листами)

Отобранные пептиды проверены через IEDB MHC-I Binding Prediction(метод: NetMHCpan 4.1 EL (IEDB recommended);выбран HLA allele reference set;порог: percentile rank < 2 (как в статье))Для пептидов, прошедших порог, оставлены уникальные последовательности (дубликаты удалены), результаты нахожятся на листах: iedb-analysis,iedb-sort, CTL_filtered
Далее пептиды проверены через IEDB Class I Immunogenicity(настройки по умолчанию (маскирование 1-го, 2-го и C-концевого остатков);сохранены числовые значения иммуногенности для каждого пептида: лист IEDB-Immunogenicity)

Пептиды проверены через ToxinPred(метод: SVM (Swiss-Prot) based;порог SVM: 0.0; пептиды с предсказанием Non-Toxin на листе non-toxin) 

Проверка на аллергенность: AllerTOP 2.0 (по одному пептиду, так как пакетная обработка недоступна); лист AllerTOP (красным отмечены пептиды с предсказанием Probable ALLERGEN, в отдельной колонке отсортированы Non-Allergen / no evidence for allergenicity)

Пептиды проверены на антигенность с помощью VaxiJen 2.0: target organism — virus, порог > 0.5; на листе final как раз последние колонки это результаты проверки на антигенность

Итого после всех фильтров осталось 174 CTL-эпитопа:
1. GP: 54
2. NP: 15
3. NSs: 21
4. RdRp: 84

Для сборки конструкции отбирались пептиды, удовлетворяющие совокупности следующих критериев (в соответствии с пайплайном статьи Tao et al., 2024):
1. Прохождение всех фильтров: NetCTL (score 1.0) → IEDB MHC-I (rank < 2) → Immunogenicity → ToxinPred (Non-Toxin) → AllerTOP (Non-Allergen) → VaxiJen/VaxiGen (Antigen).
2. Минимальный percentile rank по IEDB MHC-I (чем меньше, тем сильнее связывание с MHC-I).
3. Высокий prediction score (NetCTL COMB / IEDB score) как показатель силы предсказания.
4. Разнообразие по белкам - по одному эпитопу от каждого из четырёх белков (NP, GP, NSs, RdRp), чтобы обеспечить широкий охват антигенов.
   
Эталонные пептиды из Table 1 были найдены в нашем пуле кандидатов на промежуточных этапах (например, EKRRLRLGL для NSs, ETRLSITPV для NP с небольшим сдвигом рамки), однако они не были выбраны для конструкции, поскольку имели худшие критерии (более высокий percentile rank / более низкий score), чем альтернативные пептиды из тех же белков и такеим образом были
выбраны эти(расхождения вероятно связаны с различием версий сепверов)
- NP: FPNDVRVKW
- GP: SVLEGVHSY
- Nns: SPSLRKPLL
- RdRp: RVMNILSYR
## Скрининг HTL-эпитопов (для всех белков все в одной таблице HTL)
Для каждого из четырёх белков (GP, NP, NSs, RdRp) проведено предсказание HTL-эпитопов через IEDB MHC-II Binding Prediction(метод: NetMHCIIpan 4.1 EL (IEDB recommended); выбран full HLA reference set; длина пептидов: 15 (по умолчанию,
стандарт для MHC-II);порог: percentile rank < 0.25 (как в статье)), результатаы можно найти на листах соответствующих названию белков + белок<0,25 - здесь и все последующие этапы)

После пептиды проверены через IFNepitope(подходы: SVM based и Motif + SVM hybrid;модель: IFN-gamma versus Non IFN-gamma)результат: все пептиды классифицированы как IFN-γ Negative (при обоих подходах)

Пептиды проверены через IL4Pred Virtual Screening (модель: MHC-II binders; метод: SVM based;порог: 0.2) - оставлены пептиды с предсказанием IL4 inducer.

Пептиды проверены через IL10Pred(метод: SVM based;порог: -0.3) - результат разделён на IL10 inducer и IL10 non-inducer.

Для каждого пептида сведены три статуса: IFN-γ (все Negative), IL-4 (Inducer / Non-inducer), IL-10 (Inducer / Non-inducer)- для всх 4 белков на листе HTL_summary и для дальнейшего отбора применён строгий иммунологический критерий: IL-4 Inducer +
IL-10 Non-inducer — это обеспечивает Th2-ответ (антительный иммунитет) без иммуносупрессии

После все ущльтаты на листе final : здесь пептиды проверены через ToxinPred(метод: SVM (Swiss-Prot) based;порог SVM: 0.0;оставлены пептиды с предсказанием Non-Toxin (все 63 пептида прошли))

Пептиды проверены через AllerCatPro 2.0(результат: для всех 63 пептидов no evidence for allergenicity)(использовани AllerCatPro 2.0 так как AlgPred 2.0 (Hybrid) давал ложноположительные результаты)

Проверка на антигенность( VaxiJen)( target organism — virus;Threshold - 0.5) результаты в самой правой таблицке S-X, зеленым отметила те, которые пойдут для сборки финальной конструкции, критерии аналогичные)

Итого после всех фильтров осталось 63 HTL-эпитопа (IL-4 Inducer + IL-10 Non-inducer + Non-Toxin + Non-Allergen + IMMUNOGEN):
1. NS — 11
2. GP — 18
3. Nns — 2
4. RdRp — 32
   
выбраны следующие(к сожалению для белка Nns не нашлось варианта
удовлетворяющего требованиям) :
- RdRp: VVEFSTTRSHNIGGL
- NP: FIIVFALTRGNKIIK
- GP: PGEVVVSYGGMRVRP

Если сравнивать с Table 2 из статьи, приведены 6 эталонных HTL-эпитопов: LGFLMDNPAFAGGA и GVEGKKWKRMAANQK (RdRp), DPALGFFLMDNPAFA, DTKIFVFLTRGNK, VFALTRGNKIKAS, TKIFVFLTRGNKI (NP). Ни один не совпадает с тем что было в финальном пуле, но есть близкие по участку белка пептиды. Здесь разлчия , наверное , также связаны в различных версиях сервисов и в разбиении
пептидов
## B-клеточные эпитопы.
Использованный в статье сервер BCpred не запустился, поэтому для предсказания B-клеточных эпитопов был использован BepiPred. Результаты находятся в папках [data/BepiPred/GP](data/BepiPred/GP), [data/BepiPred/NP](data/BepiPred/NP), [data/BepiPred/NSs](data/BepiPred/NSs) и [data/BepiPred/RdRp](data/BepiPred/RdRp).

BepiPred оценивает каждый аминокислотный остаток на вероятность принадлежности к эпитопу. Таблицы с этими оценками находятся в соответствующих папках в файлах raw_output.csv. На основе них с помощью [bepipred_sliding_windows.py](scripts/bepipred_sliding_windows.py) рассчитали linear epitope score для всех скользящих фрагментов длиной 16, 18 и 20 аминокислот (как в статье) - файлы bepipred_all_windows.csv.

У BepiPred 3.0 порог 0,1512 установлен авторами модели как значение по умолчанию. Он используется для разделения аминокислотных остатков на предполагаемые эпитопные и неэпитопные. Поэтому были отобраны эпитопы, у которых средний linear epitope score больше 0,1512. Для GP таких эпитов не было, поэтому были выбраны 33 лучших эпитопа длиной 16, 33 длиной 18 и 34 длиной 20. У RdRp у всех эпитопов средняя оценка совсем низкая (самая лучшая - 0,0037), поэтому они были исключены из дальнейшего анализа.

Отобранные эпитопы были проверены на антигенность с помощью VaxiJen 2.0: target organism — virus. Результаты представлены в папке [data/BepiPred/VaxiJen](data/BepiPred/VaxiJen). Пептиды, у которых score оказался больше 0.5, были отобраны (использовались скрипты [excel_to_fasta](scripts/excel_to_fasta) и [excel_to_fasta_antigens.py](scripts/excel_to_fasta_antigens.py)) и протестированы на аллергенность с помощью AllerCatPro 2.0 (результаты в папке [data/BepiPred/AllerCatPro](data/BepiPred/AllerCatPro), все эпитопы прошли проверку) и на токсичность с помощью ToxinPred ([data/BepiPred/ToxinPred](data/BepiPred/ToxinPred), так же все прошли проверку).

В итоге для каждого белка было выбрано по одному эпитопу с высокими значениями Prediction score и Antigenicity score:

| Protein |	Epitope | Prediction score | Antigenicity score | Совпадение со статьёй |
| --- | --- | ---| --- | --- |
| GP | GQRGGRSQVSYYPAENSY | 0.0442 | 0.6380 | нет |
| NP | EYLPVGPAVMNLKVEN | 0.1886 | 0.6403 | 5 ак |
| NSs | VDLKSVAMNANTVRLEPSLG | 0.1875 | 1.0127 | да |

## Сборка мультиэпитопной вакцинной конструкции
В оригинальной статье использована следующая архитектура:

**β-defensin-3 -> EAAAK -> CTL (AAY linker) -> HTL (GPGPG linker) -> B-cell (KK linker) -> His-tag**

Мы придерживались той же схемы. Скрипт для сборки: [scripts/build_vaccine.py](scripts/build_vaccine.py). Итоговая аминоксилотная последовательность находится в файле [data/vaccine/vaccine_construct.fasta](data/vaccine/vaccine_construct.fasta).

Затем полученная конструкция была проанализирована с помощью ProtParam. Основные физикохимические параметры представлены в таблице:

| Number of amino acids | Molecular weight |	Theoretical pI | Instability index(< 40) | Aliphatic index | GRAVY |
| --- | --- | --- | --- | --- | --- |
| 223 | 24407,35 | 10,07 | 36,81 | 76,91 | -0,367 |

Теоретическая изоэлектрическая точка - 10,07. Последовательность содержит 12 отрицательно и 35 положительно заряженых аминокислот. ProtParam предсказывает белок стабильным (Instability index < 40). Период полураспада оценивается в 30 ч для ретикулоцитов млекопитающих, > 20 ч для дрожжей и > 10 ч для *Escherichia coli*. Алифатический индекс показывает термостабильность - чем он выше, тем выше термостабильность. У нашей конструкции он равен 76,91, что соответствует термостабильному белку. GRAVY -0,367 говорит о том, что белок является гидрофильным.

После этого антигенность вакцины была проверена с помощью VaxiJen. Рассчитанное значение составило 0.6018, что соответствует потенциальному антигену. Проверка через AllerTOP 2.0 показала, что белок не является антигеном. Наконец, последовательность вакцины сравнили с человеческими белками с помощью NCBI BLASTp ([data/vaccine/NSBI_blastp.csv](data/vaccine/NSBI_blastp.csv)), были обнаружены совпадения только с β-дефензином.

После всех проверок была предсказана трёхмерная структура белка. В статье для этого используется I-TASSER, но он работает слишком долго, а у нас не было столько времени, так что мы использовали ColabFold. Были предсказаны 5 моделей ([data/vaccine/ColabFold](data/vaccine/ColabFold)), из них по среднему pLDDT была выбана [модель 1](data/vaccine/ColabFold/test_5d4dd/test_5d4dd_unrelaxed_rank_001_alphafold2_ptm_model_1_seed_000.pdb). Так как белок конструкция - искусственный белок, который состоит из эпитопов разных вирусных белков, соединённых линкерами, схожих белков в природе не существует. Поэтому ColabFold может испытывать трудности с поиском эволюционно похожих последовательностей. В итоге pLDDT у всех моделей высокий только на участке, соответствующем β-дефензину. Остальные участки предсказываются с низкой уверенностью, что указывает на ограничения достоверности полученной структуры.
![pLDDT](data/vaccine/ColabFold/test_5d4dd/test_5d4dd_plddt.png)

Выбранная структура была уточнена с помощью GalaxyRefine ([data/vaccine/GalaxyWEB](data/vaccine/GalaxyWEB)). По значениям MolProbity (общая оценка геометрического качества), Clash score (количество стерических столкновений), Poor rotamers	(доля некорректных конформаций боковых цепей) и Rama favored (доля остатков в предпочтительных областях) была выбрана [уточнённая модель 1](data/vaccine/GalaxyWEB/model_1.pdb). Все значения приведены в таблице [GalaxyWEB values.xlsx](data/vaccine/GalaxyWEB/GalaxyWEB_values.xlsx)
![model](data/vaccine/color_model.png)
