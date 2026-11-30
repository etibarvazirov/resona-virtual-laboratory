import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from physics import F,response,order,score
st.set_page_config(page_title='RESONA',page_icon='〰️',layout='wide')
D=Path(__file__).parent/'data'
lang=st.sidebar.selectbox('Dil / Language / Язык',['AZ','EN','RU'],key='language')
def t(a,e,r): return (a,e,r)[['AZ','EN','RU'].index(lang)]
P=['overview','lab','blind','compare','real','evidence']
names=dict(zip(P,t(['Layihə haqqında','Virtual laboratoriya','Gizli sınaq','Strategiyaların müqayisəsi','Real eksperimentlər','Elmi nəticələr'],['About the project','Virtual laboratory','Blind challenge','Strategy comparison','Real experiments','Scientific evidence'],['О проекте','Виртуальная лаборатория','Слепой тест','Сравнение стратегий','Реальные эксперименты','Научные результаты'])))
page=st.sidebar.radio(t('Bölmə','Section','Раздел'),P,format_func=names.get,key='page')
M={'Slope':t('Meyil','Slope','Наклон'),'Even':t('Bərabər aralıq','Even spacing','Равномерный выбор'),'Random':t('Təsadüfi','Random','Случайный выбор'),'Amplitude':t('Amplitud','Amplitude','Амплитуда'),'Hybrid':t('Qarışıq','Hybrid','Гибрид'),'Full':t('Tam spektr','Full spectrum','Полный спектр')}
healthy=t('Sağlam','Healthy','Исправное'); anomaly=t('Anomaliya','Anomaly','Аномалия'); ref=t('Sağlam referans','Healthy reference','Исправный эталон'); cur=t('Cari vəziyyət','Current condition','Текущее состояние'); hz=t('Tezlik (Hz)','Frequency (Hz)','Частота (Гц)'); rms=t('Vibrasiya səviyyəsi (log₁₀ RMS)','Vibration level (log₁₀ RMS)','Уровень вибрации (log₁₀ RMS)'); budget=t('Tezlik sayı','Frequency count','Число частот'); methodlabel=t('Seçim üsulu','Selection method','Метод выбора'); ba=t('Balanslaşdırılmış dəqiqlik','Balanced accuracy','Сбалансированная точность'); ratio=t('Göstərici / hədd','Score / threshold','Оценка / порог'); testlabel=t('Sınaq','Recording','Запись')
st.markdown("""<style>
.stApp {background: linear-gradient(135deg,#dce8ed 0%,#e9efeb 55%,#dce7ee 100%); color:#183448;}
[data-testid="stSidebar"] {background:#d0e0e5;border-right:1px solid #b5cbd2;}
[data-testid="stMetric"] {background:#f5faf9;border:1px solid #b9d1d2;border-radius:16px;padding:18px;}
[data-testid="stMetricValue"] {font-size:clamp(18px,2.4vw,32px);color:#126b70;}
[data-testid="stMainBlockContainer"] {max-width:1180px;padding-top:2rem;}
h1,h2,h3 {color:#173e50 !important;letter-spacing:-.025em;}
.stButton button {border-radius:12px;border:1px solid #8bb9bb;font-weight:650;}
.stMarkdown p {line-height:1.65;}
.resona-hero {background:linear-gradient(115deg,#244b61,#327c80);color:#fff;padding:30px;border-radius:22px;margin-bottom:20px;}
.resona-hero h1 {color:white !important;font-size:3rem;margin:0;}
</style>""",unsafe_allow_html=True)
st.markdown(f'<div class="resona-hero"><small>RESONA / 05 · RESEARCH LAB</small><h1>RESONA</h1><p>{t("Kompüter elmləri və AI • Görünməyən dəyişiklikləri kəşf et","Computer science & AI • Discover invisible changes","Информатика и ИИ • Откройте невидимые изменения")}</p></div>',unsafe_allow_html=True);st.caption(t('Görünməyəni anlamaq • Fizika əsaslı rezonans analizi','Decoding the invisible • Physics-guided resonance sensing','Расшифровка невидимого • Физический анализ резонанса'));st.header(names[page])
@st.cache_data
def read(n):return pd.read_csv(D/n)
@st.cache_data
def sim(L,W,h,d,m,x,y,seed,drift):return response(L,W,h,d,(.37,.43),m,(x,y),seed=seed,drift=drift)
def explain(a,e,r):st.markdown(t(a,e,r))
def chart(x,series,ylabel,xlabel=hz,points=None,threshold=None):
    fig,ax=plt.subplots(figsize=(9,3.5),layout='constrained',facecolor='#f4f9fa');ax.set_facecolor('#f4f9fa')
    for name,y in series.items():ax.plot(x,y,label=name,marker='o' if len(x)<50 else None,ms=3)
    if points is not None:ax.scatter(*points,s=24,label=t('Seçilmiş ölçmələr','Selected measurements','Выбранные измерения'),color='#d97706',zorder=4)
    if threshold is not None:ax.axhline(threshold,ls='--',color='gray',label=t('Qərar həddi','Decision threshold','Порог решения'))
    ax.set(xlabel=xlabel,ylabel=ylabel);ax.grid(alpha=.2);ax.legend(fontsize=8);st.pyplot(fig);plt.close(fig)
def table(df,cols):st.dataframe(df.rename(columns=cols),hide_index=True)
if page=='overview':
    from ai_intro import ai_intro
    ai_intro(st,t)
    from visuals import overview_visuals
    overview_visuals(st,t)
    explain('''### Problem nədir?
Körpü, bina və maşın hissələrində dəyişikliklər həmişə gözlə görünmür. Məsələn, boşalmış bolt konstruksiyanın titrəyişini dəyişə bilər. RESONA bu dəyişiklikləri vibrasiya vasitəsilə araşdırır.
### Rezonans nədir?
Yelləncəyi düzgün ritmlə itələyəndə daha çox yellənir. Lövhə də müəyyən tezliklərdə daha güclü titrəyir. Tezlik bir saniyədəki titrəyiş sayıdır (Hz). Kütlə və sərtlik dəyişəndə rezonans da dəyişə bilər.
### Biz nə edirik?
1. Sağlam lövhənin vibrasiyasını referans kimi saxlayırıq.
2. Fiziki tənliklərlə lövhənin müxtəlif tezliklərdə reaksiyasını hesablayırıq.
3. Sağlam spektrin sürətlə dəyişdiyi nöqtələri seçirik.
4. Cari reaksiyanı referansla müqayisə edib fərqin adi ölçmə dəyişkənliyindən böyük olub-olmadığını yoxlayırıq.
### Yenilik nədədir?
Araşdırmamız fizika əsaslı tezlik seçimini, maşın öyrənməsi benchmarkını və real vibrasiya arxivlərini birləşdirir. Məqsəd bütün tezliklər əvəzinə az sayda informativ nöqtə ilə dəyişiklikləri görməkdir. Bunun dünyada ilk üsul olduğu sübut edilməyib.''','''### What is the problem?
Changes in bridges, buildings and machine parts are not always visible. A loose bolt can change vibration. RESONA investigates such changes through vibration.
### What is resonance?
Push a swing at the right rhythm and it moves more. A plate also vibrates strongly at certain frequencies. Frequency is the number of cycles per second (Hz). Changes in mass or stiffness can change resonance.
### What do we do?
1. Save a healthy vibration reference.
2. Calculate plate responses using physical equations.
3. Select frequencies where the healthy spectrum changes rapidly.
4. Compare current and reference responses against normal measurement variability.
### What is new in our project?
We combine physics-guided frequency selection, a machine-learning benchmark and real vibration archives. We investigate whether fewer informative frequencies can reveal changes. Worldwide novelty has not been established.''','''### В чём проблема?
Изменения мостов, зданий и деталей машин не всегда видны. Ослабленный болт может изменить вибрацию. RESONA исследует такие изменения по вибрации.
### Что такое резонанс?
Если толкать качели в правильном ритме, они раскачиваются сильнее. Пластина тоже сильнее вибрирует на определённых частотах. Частота — число колебаний в секунду (Гц). Изменения массы и жёсткости могут менять резонанс.
### Что мы делаем?
1. Сохраняем эталон исправной конструкции.
2. Рассчитываем отклик пластины по физическим уравнениям.
3. Выбираем частоты быстрого изменения эталонного спектра.
4. Сравниваем текущий отклик с эталоном и обычной вариативностью измерений.
### В чём вклад проекта?
Мы объединяем физический выбор частот, машинное обучение и архивы реальных вибраций. Исследуем, достаточно ли меньшего числа информативных частот. Мировой приоритет не доказан.''')
    c=st.columns(3);c[0].metric(t('Sintetik sınaq','Synthetic benchmark','Синтетический тест'),'95.25%');c[1].metric(t('Real qeydlər','Real recordings','Реальные записи'),'7/7');c[2].metric(t('Emala həssaslıq','Processing sensitivity','Чувствительность к обработке'),'50–100%')
    explain('95.25% — 100 virtual test lövhəsində 15 tezliklə ML nəticəsi. 7/7 — bir real bina modelində orijinal emal ilə düzgün qərarlar. 50–100% — emal dəyişdikdə real dəqiqliyin dəyişməsi. Bunlar eyni eksperiment deyil.','95.25% is the ML benchmark on 100 virtual test plates at 15 frequencies. 7/7 is the original processing result on one real building model. 50–100% is the real accuracy range across processing variants. These are different experiments.','95,25% — результат ML на 100 виртуальных тестовых пластинах при 15 частотах. 7/7 — исходная обработка одной реальной модели здания. 50–100% — диапазон точности при разных способах обработки. Это разные эксперименты.')
    st.warning(t('Əlavə kütlə çatın özü deyil. Tətbiq tədris və tədqiqat prototipidir, təhlükəsizlik sertifikatı deyil.','Added mass is not a crack. This is an educational research prototype, not a safety certification tool.','Добавленная масса — не трещина. Это учебный исследовательский прототип, не средство сертификации безопасности.'))
elif page in ['lab','blind','compare']:
    explain('**Məqsəd:** parametrləri dəyişərək rezonansın necə dəyişdiyini müşahidə et. Canlı demo fiziki residual üsuludur, 95.25% göstərən əvvəlki ML modeli deyil.','**Goal:** change parameters and observe resonance. The live demo uses a physical residual score, not the earlier 95.25% ML model.','**Цель:** меняйте параметры и наблюдайте резонанс. Демо использует физическую оценку отклонения, а не прежнюю ML-модель с 95,25%.')
    from visuals import plate_diagram
    with st.expander(t('Lövhə necə qurulub? Şəkilli bələdçi','How is the plate built? Illustrated guide','Как устроена пластина? Иллюстрация'),expanded=page=='lab'):
        plate_diagram(st,t)
    L=st.sidebar.slider(t('Uzunluq (sm)','Length (cm)','Длина (см)'),18.,22.,20.,key='L')/100;W=st.sidebar.slider(t('En (sm)','Width (cm)','Ширина (см)'),18.,22.,20.,key='W')/100;h=st.sidebar.slider(t('Qalınlıq (mm)','Thickness (mm)','Толщина (мм)'),.8,1.3,1.,key='h')/1000;d=st.sidebar.slider(t('Sönüm','Damping','Затухание'),.008,.045,.02,key='d');drift=st.sidebar.checkbox(t('Ölçmə dəyişkənliyi','Measurement variability','Вариативность измерений'),True,key='drift')
    explain('Uzunluq və en lövhənin ölçüsüdür. Qalınlıq onun əyilmə sərtliyinə təsir edir. Sönüm vibrasiyanın nə qədər tez zəiflədiyini bildirir. Ölçmə dəyişkənliyi səs-küy və həyəcanlandırma fərqlərini imitasiya edir.','Length and width set plate size. Thickness affects bending stiffness. Damping describes how quickly vibration fades. Measurement variability simulates noise and excitation changes.','Длина и ширина задают размер. Толщина влияет на жёсткость изгиба. Затухание описывает ослабление колебаний. Вариативность имитирует шум и изменения возбуждения.')
    if page=='blind':
        new_trial=st.button(t('Yeni gizli sınaq','New hidden trial','Новый слепой тест'),key='new')
        if 'challenge' not in st.session_state or new_trial:
            rng=np.random.default_rng();st.session_state.challenge=(float(rng.choice([0,rng.uniform(.5,15)])),*rng.uniform(.12,.88,2),int(rng.integers(100,1000000)));st.session_state.truth_visible=False
        m,x,y,seed=st.session_state.challenge
        explain('Gizli vəziyyət təsadüfi seçilir. Əvvəl qərarı oxu, sonra həqiqəti aç. Səhv qərar da elmi nəticədir.','A hidden condition is randomly selected. Read the decision before revealing the truth. A wrong decision is also a scientific result.','Скрытое состояние выбирается случайно. Сначала прочитайте решение, затем откройте истину. Ошибка тоже научный результат.')
    else:
        m=st.sidebar.slider(t('Əlavə kütlə (q)','Added mass (g)','Добавленная масса (г)'),0.,15.,5.,.5,key='mass');x=st.sidebar.slider(t('Üfüqi mövqe x/L','Horizontal position x/L','Горизонтальная позиция x/L'),.12,.88,.65,key='x');y=st.sidebar.slider(t('Şaquli mövqe y/W','Vertical position y/W','Вертикальная позиция y/W'),.12,.88,.35,key='y');seed=11
        explain('Kütlə 0 olduqda əlavə yük yoxdur. x/L və y/W mövqeni 0–1 aralığında göstərir; 0.5 mərkəzdir.','Mass 0 means no added load. x/L and y/W locate the mass on a 0–1 scale; 0.5 is the centre.','Масса 0 означает отсутствие груза. x/L и y/W задают положение от 0 до 1; 0,5 — центр.')
    k=st.sidebar.select_slider(budget,[5,10,15,25,40],15,key='k');method=st.sidebar.selectbox(methodlabel,list(M)[:-1],format_func=M.get,key='method')
    a,r=sim(L,W,h,d,0,.5,.5,10,drift);b,c=sim(L,W,h,d,m,x,y,seed,drift)
    def evaluate(p):
        ix=order(r,p,k);s=score(r[ix],c[ix]);cal=[score(r[ix],sim(L,W,h,d,0,.5,.5,j,drift)[1][ix]) for j in range(20,40)];th=max(float(np.quantile(cal,.95)),1e-8);return ix,s,th
    ix,s,th=evaluate(method);decision=s>th
    if page=='blind':
        signature=(seed,L,W,h,d,drift,k,method)
        if st.session_state.get('trial_signature')!=signature:
            st.session_state.truth_visible=False
            st.session_state.trial_signature=signature
    st.subheader(t('02 · Ölçmə və qərar','02 · Measurement and decision','02 · Измерение и решение'))
    cc=st.columns(3);cc[0].metric(budget,f'{k}/261');cc[1].metric(ratio,f'{s/th:.3f}');cc[2].metric(t('Demo qərarı','Demo decision','Решение демо'),anomaly if decision else t('Anomaliya aşkarlanmadı','No anomaly detected','Аномалия не обнаружена'))
    explain(f'Göstərici seçilmiş tezliklərdə log-vibrasiya fərqinin medianı çıxıldıqdan sonra maksimum mütləq qiymətidir. Hədd 20 sağlam simulyasiyanın 95-ci persentilindən alınır ({th:.4g}). Nisbət 1-dən böyükdürsə anomaliya siqnalı verilir. Bu, ehtimal və ya təsdiqlənmiş təhlükəsizlik həddi deyil.',f'The score is the maximum absolute median-centred log-vibration difference at selected frequencies. The threshold is the 95th percentile of 20 healthy simulations ({th:.4g}). Ratio above 1 flags an anomaly. It is not a probability or validated safety threshold.',f'Оценка — максимум абсолютной разности логарифмов вибрации после вычитания медианы на выбранных частотах. Порог — 95-й процентиль 20 исправных симуляций ({th:.4g}). Отношение выше 1 означает сигнал аномалии. Это не вероятность и не проверенный порог безопасности.')
    st.info(t('Məsələn, nisbət 1.4 olarsa, fərq həddən 40% böyükdür. 0.8 olarsa, həddin 80%-idir. Həddin altında qalmaq zədənin olmadığını sübut etmir.','For example, 1.4 means 40% above the threshold; 0.8 means 80% of it. Below threshold does not prove absence of damage.','Например, 1,4 — на 40% выше порога; 0,8 — 80% порога. Значение ниже порога не доказывает отсутствие повреждения.'))
    st.subheader(t('03 · Rezonans spektri','03 · Resonance spectrum','03 · Спектр резонанса'))
    chart(F,{ref:r,**({cur:c} if page!='blind' else {})},rms,points=(F[ix],c[ix]))
    explain('Üfüqi ox tezlikdir, şaquli ox vibrasiyanın loqarifmik səviyyəsidir. Zirvələr rezonansa işarə edir. Nöqtələr seçilmiş cari ölçmələrdir. Yüksək zirvə təkbaşına zədə demək deyil.','Horizontal axis is frequency; vertical axis is logarithmic vibration level. Peaks indicate resonance. Dots are selected current measurements. A high peak alone does not mean damage.','Горизонтальная ось — частота, вертикальная — логарифмический уровень вибрации. Пики указывают на резонанс. Точки — выбранные текущие измерения. Высокий пик сам по себе не означает повреждение.')
    st.subheader(t('04 · Titrəyişin məkan xəritəsi','04 · Spatial vibration map','04 · Пространственная карта колебаний'))
    f=st.selectbox(hz,sorted(F[ix].tolist()) if page=='blind' else F.tolist(),key='freq_'+page);j=int(np.where(F==f)[0][0]);fig,ax=plt.subplots(1,2,figsize=(8,3.5),layout='constrained');vmax=max(a[j].max(),b[j].max(),1e-15)
    for axis,z,title in zip(ax,[a[j],b[j]],[ref,cur]):
        im=axis.imshow(z,origin='lower',cmap='magma',vmin=0,vmax=vmax,extent=[0,1,0,1]);axis.set(title=title,xlabel='x/L',ylabel='y/W')
    fig.colorbar(im,ax=ax.tolist(),label=t('Amplitud (model vahidi)','Amplitude (model units)','Амплитуда (ед. модели)'));st.pyplot(fig);plt.close(fig)
    explain('Açıq rəng güclü, tünd rəng zəif titrəyişi göstərir. Hər iki xəritənin rəng şkalası eynidir. Bunlar fiziki modelin hesabladığı amplitud xəritələridir, fotoşəkil deyil.','Bright means stronger vibration; dark means weaker. Both maps share a colour scale. These are calculated amplitude maps, not photographs.','Светлый цвет — сильная вибрация, тёмный — слабая. Шкала общая для обеих карт. Это расчётные карты амплитуды, не фотографии.')
    if page=='blind':
        st.subheader(t('05 · Həqiqəti yoxla','05 · Check the truth','05 · Проверьте истину'))
        if st.button(t('Həqiqəti aç','Reveal truth','Открыть истину'),key='reveal_button'):st.session_state.truth_visible=True
        if st.session_state.truth_visible:st.write(f'{t("Əlavə kütlə","Added mass","Добавленная масса")}: {m:.2f} g; x/L={x:.2f}; y/W={y:.2f}');st.info(t('Qərar doğrudur','Correct decision','Верное решение') if decision==(m>0) else t('Qərar səhvdir','Incorrect decision','Ошибочное решение'))
    if page=='compare':
        explain('Meyil sürətli dəyişən nöqtələri, amplitud güclü vibrasiyanı, qarışıq hər ikisini seçir. Bərabər aralıq spektri yayılmış nöqtələrlə örtür; təsadüfi seçim sabit toxumla aparılır.','Slope selects rapidly changing points, amplitude selects strong vibration, hybrid combines both. Even spreads points across the spectrum; random uses a fixed seed.','Наклон выбирает быстро меняющиеся точки, амплитуда — сильные колебания, гибрид объединяет оба. Равномерный метод покрывает спектр, случайный использует фиксированное зерно.')
        rows=[]
        for p in list(M)[:-1]:
            _,ss,tt=evaluate(p);rows.append({methodlabel:M[p],ratio:round(ss/tt,3),t('Qərar','Decision','Решение'):anomaly if ss>tt else t('Siqnal yoxdur','No flag','Нет сигнала')})
        st.dataframe(pd.DataFrame(rows),hide_index=True);explain('Bir sınaqda böyük göstərici daha yüksək dəqiqlik demək deyil. Hər üsulun öz sağlam həddi var.','A larger score in one trial does not mean higher accuracy. Each method has its own healthy threshold.','Большая оценка в одном тесте не означает более высокую точность. У каждого метода свой порог.')
elif page=='real':
    explain('Bu bölmə arxivdəki real ölçmələri göstərir, yeni sensor ölçməsi aparmır. Bina modelində boltlar boşaldılıb; lövhələrdə kütlə və bolt sıxlığı dəyişdirilib.','This page replays archived measurements, not live sensors. Bolts were loosened in the building model; mass and bolt torque were varied in plate experiments.','Здесь показаны архивные измерения, не живые датчики. В модели здания ослабляли болты; в опытах с пластинами меняли массу и затяжку болтов.')
    ds=st.selectbox(t('Məlumat dəsti','Dataset','Набор данных'),['building','plates'],format_func=lambda v:t('Bina modeli','Building model','Модель здания') if v=='building' else t('Lövhə eksperimentləri','Plate experiments','Опыты с пластинами'),key='ds')
    if ds=='building':
        p=read('building_recording_predictions.csv');method=st.selectbox(methodlabel,p.method.unique(),format_func=M.get,key='realmethod');k=st.selectbox(budget,sorted(p[p.method==method].k.unique()),key='realbudget');q=p[(p.method==method)&(p.k==k)];seed=st.selectbox(t('Təkrar seçimin nömrəsi','Selection repeat ID','Номер повтора выбора'),q.seed.unique(),key='seed');q=q[q.seed==seed].sort_values('test');chart(q.test,{ratio:q.ratio},ratio,testlabel,threshold=1)
        table(q.assign(label=q.label.map({0:healthy,1:anomaly}),prediction=q.prediction.map({0:healthy,1:anomaly}))[['test','label','ratio','prediction']],{'test':testlabel,'label':t('Həqiqi vəziyyət','Actual condition','Истинное состояние'),'ratio':ratio,'prediction':t('Qərar','Decision','Решение')})
        explain('11–14 sağlam, 15–17 dəyişdirilmiş qeydlərdir. Nisbət 1-dən böyükdürsə sistem anomaliya bildirir. Cəmi yeddi qeyd və bir bina var; 7/7 universal dəqiqlik deyil.','11–14 are healthy, 15–17 modified recordings. Ratio above 1 flags an anomaly. Only seven recordings and one building are available; 7/7 is not universal accuracy.','11–14 — исправные, 15–17 — изменённые записи. Отношение выше 1 означает аномалию. Всего семь записей и одно здание; 7/7 не универсальная точность.')
        z=np.load(D/'building_spectra.npz');test=st.selectbox(testlabel,list(range(11,18)),key='record');chart(z['frequency'],dict(zip('ABCD',np.median(z[str(test)],axis=0).T)),t('Emal edilmiş spektr','Processed spectrum','Обработанный спектр'))
        explain('A–D dörd sensorun reaksiyasıdır. Qrafik bloklar üzrə median spektri göstərir. Bütün tezliklər ilkin ölçmədə əldə edilib; az nöqtə seçimi real ölçmə vaxtının azalmasını sübut etmir.','A–D are four sensor responses. The chart shows median spectra across blocks. All frequencies were originally acquired; selecting fewer bins does not prove acquisition-time savings.','A–D — отклики четырёх датчиков. Показан медианный спектр по блокам. Все частоты были измерены; выбор меньшего числа точек не доказывает экономию времени.')
        q=read('building_quality.csv');table(q,{'test':testlabel,'blocks':t('Bloklar','Blocks','Блоки'),'samples':t('Nümunələr','Samples','Отсчёты'),'median_input_condition':t('Şərtlənmə ədədi','Condition number','Число обусловленности')});st.warning(t('11–12-ci qeydlərdə şərtlənmə ədədi çox böyükdür: kiçik giriş xətaları hesablamanı dəyişə bilər.','Recordings 11–12 have very high condition numbers: small input errors can affect calculations.','У записей 11–12 очень большое число обусловленности: малые ошибки входа могут влиять на расчёт.'))
    else:
        q=read('plates_summary.csv');q=q[(q.band=='primary')&(q.variant=='main')&(q.metric=='scalar')&(q.budget==15)].copy();q.policy=q.policy.map({**M,'Adaptive':t('Adaptiv','Adaptive','Адаптивный')});table(q[['dataset','policy','mean','count']],{'dataset':t('Mənbə','Source','Источник'),'policy':methodlabel,'mean':t('Dəyişiklik zənginləşməsi','Change enrichment','Обогащение изменений'),'count':t('Vəziyyət sayı','Conditions','Состояния')});explain('Zənginləşmə seçilmiş nöqtələrdə orta dəyişiklik / bütün intervalda orta dəyişiklikdir. 2× ikiqat güclü dəyişiklik deməkdir, 200% dəqiqlik deyil. KU Leuven və LDV ayrı fiziki lövhələrdir.','Enrichment is mean change at selected points divided by mean change across the band. 2× means twice the change, not 200% accuracy. KU Leuven and LDV are separate physical plates.','Обогащение — среднее изменение в выбранных точках, делённое на среднее по диапазону. 2× означает двойное изменение, не точность 200%. KU Leuven и LDV — разные физические пластины.')
else:
    explain('**Nəticələri necə oxumalı?** Balanslaşdırılmış dəqiqlik sağlam və zədələnmiş siniflərin düzgün tanınma faizlərinin ortasıdır. AUROC sıralama qabiliyyətidir: 1 ideal sıralama, 0.5 təsadüfi səviyyədir.','**How to read results:** balanced accuracy averages the correct recognition rates for healthy and damaged classes. AUROC measures ranking: 1 is perfect ranking, 0.5 is chance level.','**Как читать результаты:** сбалансированная точность — среднее долей правильного распознавания исправных и повреждённых состояний. AUROC измеряет ранжирование: 1 — идеальное, 0,5 — случайное.')
    st.subheader(t('03C — Sintetik sınaq','03C — Synthetic benchmark','03C — Синтетический тест'));q=read('synthetic_metrics.csv');pol={'reference_slope':M['Slope'],'adaptive_zoom':t('Adaptiv','Adaptive','Адаптивный'),'even':M['Even']};chart([5,10,15,25,40],{v:100*q[q.policy==p].sort_values('k').balanced_accuracy.to_numpy() for p,v in pol.items()},ba+' (%)',budget)
    explain('100 ayrı virtual test lövhəsində 15/261 nöqtə ilə meyil üsulu 95.25%, adaptiv üsul 91.75% nəticə verdi. 94.25% az cari nöqtə istifadə edildi; sağlam referansın əldə edilməsi bu hesabda yoxdur. Adaptiv üstünlük təsdiqlənmədi.','On 100 held-out virtual plates, slope reached 95.25% and adaptive 91.75% at 15/261 bins. 94.25% fewer current bins were used, excluding healthy reference acquisition. Adaptive superiority was not established.','На 100 отдельных виртуальных пластинах наклон дал 95,25%, адаптивный метод — 91,75% при 15/261 точках. Текущих точек на 94,25% меньше, без учёта получения эталона. Превосходство адаптивного метода не подтверждено.')
    st.subheader(t('04C — Real bina','04C — Real building','04C — Реальное здание'));q=read('building_metrics.csv');chart([5,10,15,25,40],{M[p]:100*q[q.method==p].sort_values('k').BA.to_numpy() for p in list(M)[:-1]},ba+' (%)',budget);explain('15 nöqtədə meyil 7/7 düzgün qərar verdi. Bərabər seçim 10 nöqtədə də 7/7 verdi. Deməli meyil həmişə üstün deyil.','Slope classified 7/7 at 15 bins. Even spacing also classified 7/7 at 10 bins. Slope is not always superior.','Наклон дал 7/7 при 15 точках. Равномерный выбор дал 7/7 при 10 точках. Наклон не всегда лучше.')
    st.subheader(t('04D — Dayanıqlılıq','04D — Robustness','04D — Устойчивость'));q=read('robustness_metrics.csv');q=q[(q.method=='Slope')&(q.cohort=='all')].copy();v={'original':t('Orijinal','Original','Исходный'),'Gx_only':'Gx','Gy_only':'Gy','dominant_input':t('Dominant giriş','Dominant input','Главный вход'),'ridge_1e-4':'Ridge 10⁻⁴','ridge_1e-2':'Ridge 10⁻²'};q.variant=q.variant.map(lambda x:v.get(x,x));table(q[['variant','BA','AUROC','sensitivity','specificity']],{'variant':t('Emal üsulu','Processing method','Метод обработки'),'BA':ba,'sensitivity':t('Zədənin tanınması','Damage sensitivity','Чувствительность'),'specificity':t('Sağlamın tanınması','Healthy specificity','Специфичность')});explain('Emal dəyişdikdə dəqiqlik 50–100% arasında dəyişdi. Problemli iki qeyd çıxarılanda beş qeyddə AUROC 1 oldu, lakin bu sonradan aparılan analizdir və müstəqil qərar həddi yoxdur. Əsas kəşf: tezlik seçimi ilə yanaşı ölçmə keyfiyyəti də vacibdir.','Accuracy ranged from 50–100% across processing variants. Removing two problematic recordings yielded AUROC 1 on five recordings, but this was post-hoc and has no independent decision threshold. Key finding: measurement quality matters alongside frequency selection.','Точность менялась от 50 до 100% при разных способах обработки. После исключения двух проблемных записей AUROC равен 1 на пяти записях, но это анализ постфактум без независимого порога. Главный вывод: качество измерений важно наряду с выбором частот.')
    st.markdown(t('### Məlumat mənbələri','### Data sources','### Источники данных'));st.markdown('[Zenodo 15516419](https://zenodo.org/records/15516419) · [KU Leuven](https://zenodo.org/records/11033677) · [LDV](https://zenodo.org/records/22311303)')
