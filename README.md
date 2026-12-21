# immunoinformatics_project
Проект по иммуноинформатике
## B-клеточные эпитопы.
Использованный в статье сервер BCpred не запустился, поэтому для предсказания B-клеточных эпитопов был использован BepiPred. Результаты находятся в папках [data/BepiPred/GP](data/BepiPred/GP), [data/BepiPred/NP](data/BepiPred/NP), [data/BepiPred/NSs](data/BepiPred/NSs) и [data/BepiPred/RdRp](data/BepiPred/RdRp).

BepiPred оценивает каждый аминокислотный остаток на вероятность принадлежности к эпитопу. Таблицы с этими оценками находятся в соответствующих папках в файлах raw_output.csv. На основе них рассчитали linear epitope score для всех скользящих фрагментов длиной 16, 18 и 20 аминокислот (как в статье) - файлы bepipred_all_windows.csv.

