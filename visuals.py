import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch

def plate_diagram(st,t):
    fig,ax=plt.subplots(figsize=(8,3.2),facecolor='#edf5f5');ax.set(xlim=(0,10),ylim=(0,5));ax.axis('off')
    ax.add_patch(Polygon([(1,2),(6,2),(8,3.8),(3,3.8)],facecolor='#83b9c3',edgecolor='#244b61',lw=2))
    ax.add_patch(Polygon([(1,2),(6,2),(6,1.8),(1,1.8)],facecolor='#416b80'))
    ax.add_patch(Polygon([(6,2),(8,3.8),(8,3.6),(6,1.8)],facecolor='#31596b'))
    ax.add_patch(Circle((5.5,2.9),.25,color='#d58b39'))
    for xy,txt,xytext in [((5.5,2.9),t('Əlavə kütlə','Added mass','Добавленная масса'),(7.5,4.6)),((3.5,1.9),t('Uzunluq L','Length L','Длина L'),(3.5,.7)),((7,2.8),t('En W','Width W','Ширина W'),(9,2.6)),((1.1,1.9),t('Qalınlıq h','Thickness h','Толщина h'),(.9,.2))]:
        ax.annotate(txt,xy,xytext,ha='center',fontsize=11,color='#183448',arrowprops=dict(arrowstyle='->',color='#31596b'))
    st.pyplot(fig);plt.close(fig)
    st.caption(t('Sxematik təsvir: nazik alüminium lövhə və əlavə yük. Ölçülər miqyaslı deyil.','Schematic: thin aluminium plate and added load. Not to scale.','Схема: тонкая алюминиевая пластина и груз. Не в масштабе.'))

def overview_visuals(st,t):
    st.subheader(t('Görünməyən problemi necə görmək olar?','How can we see an invisible problem?','Как увидеть невидимую проблему?'))
    c=st.columns(2)
    with c[0]:
        fig,ax=plt.subplots(figsize=(5,3),facecolor='#edf5f5');ax.set(xlim=(-2,2),ylim=(-.4,3.3));ax.axis('off');ax.plot([-1.5,1.5],[3,3],lw=6,color='#31596b');ax.plot([0,0],[3,.6],color='#7998a4',ls='--');ax.plot([0,1.2],[3,1],lw=3,color='#167b80');ax.plot([.9,1.5],[1,1],lw=7,color='#d58b39');ax.add_patch(FancyArrowPatch((-.8,.9),(.8,.9),connectionstyle='arc3,rad=.35',arrowstyle='->',mutation_scale=16,color='#167b80'));ax.set_title(t('Yelləncək və rezonans','Swing and resonance','Качели и резонанс'),color='#183448');st.pyplot(fig);plt.close(fig)
        st.write(t('Yelləncəyi düzgün ritmlə itələsək, hər təkan əvvəlki hərəkəti gücləndirir. Bu, rezonansın sadə nümunəsidir.','Push a swing at the right rhythm and each push reinforces motion. This illustrates resonance.','Толчки в правильном ритме усиливают движение качелей. Это пример резонанса.'))
    with c[1]:
        f=np.linspace(0,10,500);fig,ax=plt.subplots(figsize=(5,3),facecolor='#edf5f5',layout='constrained');ax.set_facecolor('#edf5f5');ax.plot(f,1/(.4+(f-5)**2),label=t('Sağlam','Healthy','Исправное'),color='#167b80',lw=2);ax.plot(f,1/(.4+(f-4.3)**2),label=t('Dəyişmiş','Changed','Изменённое'),color='#d58b39',lw=2);ax.set(xlabel=t('Tezlik','Frequency','Частота'),ylabel=t('Titrəyiş','Vibration','Колебания'));ax.legend();ax.grid(alpha=.2);st.pyplot(fig);plt.close(fig)
        st.write(t('Yük dəyişəndə rezonans zirvəsi yerini dəyişə bilər. Bu qrafik anlayışı izah edən sxemdir, real ölçmə deyil.','A changed load can shift a resonance peak. This is a conceptual illustration, not measured data.','Изменение нагрузки может сдвинуть пик резонанса. Это иллюстрация, не измерение.'))
    plate_diagram(st,t)
    st.subheader(t('Tədqiqatın iş prinsipi','Research workflow','Этапы исследования'))
    for col,(n,txt) in zip(st.columns(4),[(1,t('Sağlam referans','Healthy reference','Эталон')),(2,t('Tezlik seçimi','Frequency selection','Выбор частот')),(3,t('Cari ölçmə','Current measurement','Измерение')),(4,t('Müqayisə və qərar','Compare and decide','Сравнение и решение'))]):
        with col: st.metric(txt,f'{n:02d}')
    with st.expander(t('Niyə bu problem vacibdir?','Why does this matter?','Почему это важно?'),expanded=True):
        st.write(t('Konstruksiyanı sökmədən dəyişiklik əlamətlərini tapmaq texniki baxışa kömək edə bilər. Lakin temperatur, sensor xətası və yük də vibrasiyanı dəyişə bilər. Buna görə siqnalı zədənin qəti sübutu kimi qəbul etmirik.','Finding signs of change without dismantling a structure may assist inspection. Temperature, sensor errors and loading also change vibration, so a flag is not definitive proof of damage.','Поиск изменений без разборки может помочь осмотру. Температура, ошибки датчиков и нагрузка также меняют вибрацию, поэтому сигнал не является доказательством повреждения.'))
    with st.expander(t('Özün sına: üç sadə eksperiment','Try three simple experiments','Три простых опыта'),expanded=True):
        st.markdown(t('1. Virtual laboratoriyada kütləni 0-dan 10 qrama dəyiş və zirvələri müqayisə et.\n2. Gizli sınaqda 5 və 15 tezliklə qərarı müqayisə et.\n3. Real eksperimentlərdə 11 və 15-ci qeydləri müqayisə et.','1. Change mass from 0 to 10 g in the virtual lab and compare peaks.\n2. Compare decisions at 5 and 15 frequencies in the blind test.\n3. Compare recordings 11 and 15 in real experiments.','1. Измените массу от 0 до 10 г и сравните пики.\n2. Сравните решения при 5 и 15 частотах.\n3. Сравните реальные записи 11 и 15.'))
