"""
bai moi
Data Science machine learning
python course

muc luc
1. Machine learning : tong quan ve machine learning
2. Supervised learning : cac mo hinh co ban
3. Unsupervised learning : cac mo hinh co ban
4. Data visualization: truc quan hoa du lieu
5. Model evaluation: huan luyen va danh gia mo hinh
6. Project: xay dung mo hinh voi datasets


1. Tong quan ve machine learning va data science
ben nuoc ngoai: computer science la lon nhat va trong computer science se co information technology
tuy nhien o viet nam lai dinh nghia nguoc lai
AI dang duoc hieu la cai phan con cua computer scienece (theo ben nuoc ngoai)
con o viet nam thi AI la phan con cua information technology

AI: tap trung vao viec giup cho may tinh co tri thong minh rieng co kha nang hoat dong, phan ung va lam viec giong nhu con nguoi va tu do giup cho may tinh co kha nang thucj hien cac cong viec khac nhau
(truoc day duoc thuc hien boi con nguoi) voi do chinh xac cao hon dang tin cay hon va hieu qua hon
ung dung cua AI: co the ung dung va su dung cho hau het cac nganh nghe

Machine learning la linh vuc con cua AI : ML su dung cac thuat toan cho phep may tinh co the hoc hoi tu du lieu cach de thuc hien cac cong viec khac nhau ma khong can phai duoc lap trinh 1 cach tuong minh
neu bat ky 1 thuat toan nao la thuat toan cua ML thi no cung la thuat toan cua AI , nhung nguoc lai thi chua chac dung

lap trinh tuong minh (rule based AI): chi co if... else , mo hinh k can suy luan hay phan tich gi ca, chung ta chi can cai dat cac rule cho no, sau do khi chay no se can cu theo cac rule do de lam neu thoa man 1 trong cac rule se co kq nhu nay con k thoa man se co kq khac
-> hinh thuc tren van duoc goi la AI nhung kp machine learning

machine learning la giup cho mo hinh co kha nang hoc hoi ma khong can lap trinh 1 cach tuong minh

lap trinh khong tuong minh (model based AI) : ta k chi ro cho mo hinh la lam ntn , ma cho mo hinh hoc, lam quen voi nhung truong hop trong qua khu de tu do mo hinh se rut ra 1 quy luat , 1 quan he giua input va output label
-> day la yeu to de danh gia 1 mo hinh co phai mo hinh machine learning hay k
=> Ket luan: da la machine learning thi chac chan la AI, con neu la AI thi chua chac la machine learning
AI se co nhieu dang, co mo hinh AI rat co ban va co mo hinh AI rat phuc tap

Vi sao nguoi ta phai tiep can den machine learning
neu tiep can theo cach tuong minh thi no se co kha nhieu han che khi ma so luong to hop kha nang qua nhieu
rule-based kho su dung khi mo hinh co qua nhieu truong hop , nhieu input dau vao, nhieu cach ket hop khac nhau
machine learning duoc xay dung dua tren human learning

ben trong machine learning la deep learning , deep learning la mo hinh con cua machine learning
deep learning la 1 loai machine learning dac biet duoc lay cam hung tu chuc nang te bao nao cua con nguoi , hay con goi la mang than kinh ( hay la neual network)
deep learning doi hoi nhieu thu hon machine learning: doi hoi nhieu du lieu hon, du lieu phuc tap hon, phan cung khoe moi training duoc deep learning
deep learning la mang con vo cung hap dan cua machine learning va hau het cac AI hien nay hau het deu la ket qua cua deep learning
hoc machine learning la co hoc ve cach danh gia mo hinh

chatgpt,... la ung dung cua deeplearning , tuy nhien machine learning lai duoc dung rat nhieu

data science: la su giao thao giua nhieu mang khac nhau : computer science (theo cach goi cua the gioi va information technology theo cach goi cua viet nam ), mathematics,, domain expertise (kien thuc chuyen mon)
muon lam ve data scienctist phai hoc gioi data science, tuy nhien mang quyet dinh 1 nguoi gioi hay khong khon gphu thuoc qua nhieu vao computer science hay mathematics ma la domain exepertise
neu lam o cac mang khac nhau se can kien thuc chuyeen mon(domain exertise) o cac mang do de phu tro cho cong viec
domain expertise la mang kho nhat vi khong duoc trang bi truoc, mang nay chi co khi bat dau di lam, no se la kinh nghiem tich luy va kien thuc khi duoc cac senior chi day
domain khong ai giong cua ai
data science kp mang con cua AI, kp mang con cua machine learning , cung kp mang con cua deep learning
tuy nhien khi lam data scientist thi se can dung kien thuc, ki nang cua AI, machine , deep learning , 1 trong so task chinh cuar data sciene la xay dung mo hinh phong doan cua 1 van de nao do
khi lam ve data scientist con cac kien thuc ngoai machine-deep learning la data analysis, truc quan hoa du lieu
se co 2 role co su tuong dong voi nhau, la machine learning engineer va data science, tuy nhien o cac cong ty be thi 2 role nay gan nhu rat mo nhat , khong co su khac biet ro raang
role data scientist se la prototype,, xay dung mo hinh lam duoc dieu gi day
machine learning thien huong ve trien khai nhieu hon , khi da co 1 mo hinh machine learning hoac 1 mo hinh du doan r , lam ntn de trien khai no , chay no trong thuc te
tuy nhien no chi ro rang khi lam o cty lon
AI enginneer se thien huong ve deep learning nhieu hon
khong co data engineer se k co data scienctis

tong quan khai niem:
AI: dua ra hanh dong tu du lieu
machine learning: mo hinh hoc hoi tu du lieu
deep learning: mo hinh hoc hoi rat nhieu tu du liue
data science: tao ra gia tri tu du lieu
khac nhau giua data analysis va data scientist
ca 2 nguoi deu su dung du lieu
data analys: phan tich nhung thu da va dang xay ra
data science: du doan nhung thu se xay ra

machine learning model (tong quan) co the ung dung cho deep learning:

input ( feature vetor- ma hoa dang vecto) -> model -> output(prediction)

may moc chi hieu duoc 2 thu 0 va 1
nhu binh thuong khi muon may hieu duoc dieu gi chung ta can ma hoa ve dang nhi phan la 0 va 1, tuy nhien khi dung python thi chung ta k nhat thiet phai dua ve 0 va 1 ma chung ta co the dua ve dang so, ve bieu do vecto( vecto hoa)
input dau vao nhin chung la feature vecto, tuy nhien se co nhung ngoai le
sau khi dua input vao trong mo hinh, mo hinh se phai tuong tac voi input de tao ra output
cac mo hinh chi khac nhau ve do phuc tap, lien quan den cac thuat toan
luon phai hieu con nugoi hoc nhu nao thi may cx se hoc nhu the
dataset: dang hay gap nhat la dang bang (tabular data)
2 dinh dang co ban : file excel (xls) , csv
deep learning lai co 2 nhanh : nlp, computer vision

feature (thuoc tinh) no se la gia tri trong cac cot o tabular data
trong 1 tabular data co rat nhieu dang thuoc tinh tuy nhien co 2 dang co ban :
thuoc tinh dang so (numerical): integer, float
thuoc tinh dang phan loai (categorical): nominal (dinh danh VD: VN, US, red , green,...), ordinal(thu bac VD: happy, normal, sad), boolean(logic)
khong phai tai lieu nao cung goi la numerical va categorical
cac dang goi khac (han lam) cua 2 thuoc tinh tren
numeric(al) feature: quantitative feature ( thuoc tinh dinh luong )
categorical feature: qualitative feature ( thuoc tinh dinh tinh )

trong bang du lieu neu thay du lieu la so thi co the la numeric feature tuy nhien se co 1 vai truong hop ngoai le nhu : so dien thoai, ma vung ,...
lap trinh nhieu khi k giup chung ta phan loai duoc kieu du lieu, chung ta phai dua vao y nghia cua no
VD: nhu so dien thoai, neu ta dung lap trinh no se in ra kieu du lieu la numeric feature tuy nhien thuoc tinh chinh xac cua no lai kp nhu vayy

numeric feature se co vo so gia tri khac nhau
categorical feature se co huu han gia tri khac nhau

nominal feature : giua nhung gia tri khac nhau, chung binh dang ve quan he, k co thu bac giua cac gia tri VD REd, blue, yellow , hoac la quoc tich giua cac quoc gia, cac gia tri nay binh dang voi nhau va k co thu bac
ordinal feature: no cung la categorical feature tuy nhien giua nhung gia tri no lai co su phan cap thu bac
nominal va ordinal nhieu nguoi hay nham voi nhau tuy nhien nominal thi k co thu bac con ordinal lai co thu bac

ngoai numeric va categirical: con cac loai khac nhu timestamp( nhan thoi gian : gio , phut , giay), interval (tu A-B)

khi hoc ve AI noi chung , data science noi rieng phai quan tam 2 thu: du lieu va mo hinh
VN co du lieu nhung k co ki thuat
data: ton tai xung quanh khap chung ta,tuy nhien no moi chi la raw data( du lieu tho) hoac unlabel data(du lieu chua danhnhan)
viec ngoi gan tag cho du lieu duoc goi la danh nhan du lieu (data labelling hoac data annotation) giup bien doi tu du lieu chua danh nhan thanh du lieu duoc danh nhan
dang sau tat ca cac mo hinh AI hien nay nhu chatgpt, gemini,... co duoc coi la phat trien thi 1 du lieu duoc coi la labelled data khi co su nhung tay cua con nguoi vao/ su can thiep cua con nguoi thi luc do moi goi la labeled data
cac phuong thuc hoc trong machine learning
trong machine learning se co khoang vai chuc thuat toan khac nhau va se co rat nhieu cach khac nhau de phan loai thuat toan nay , tuy nhien cach pho bien nhat la nguoi ta phan loai theo cac phuong thuc hoc
cac thuat toan trong machine learning se duoc phan ra lam 3 nhom chinh
Supervised learning(hoc co giam sat) : day la ho cua cac thuat toan pho bien nhat trong machine learning va nhieu ung dung nhat, danh nhieu thoi gian nhat de hoc
supervised learning la nhung thuat toan co su dung du lieu co danh nhan (labelled data) de huan luyen mo hinh , voi moi input se co output tuong ung
trong supervised learning duoc chia lam 2 loai: classification va regression
classification (phan loai): label cua data , label cua input duoc chia thanh 1 so cac huu han nhom gia tri khac nhau  VD: de xac dinh cuoc goi co phai lua dao hay khong se co 2 label la : Lua dao hoac Khong lua dao
        1. Fraud detection
        2. Email spam detection
        3. Diagnostics
        4. Image classification


regression (hoi quy) output la vo han va su dung labeled data de huan luyen VD nhu dinh gia nha, output se co rat nhieu gia tri  :
        1. Risk assessment
        2. Score prediction

output cua supervised learning rat tuong minh => rat de giai thsich ket qua

Unsupervised learning ( hoc k co giam sat): la huan luyen mo hinh nhung k cho no biet label, huan luyen bang nhung du lieu k co label  , con cac bai toan ve he thong goi y (k can du lieu co nhan ma model se dua vao su tuong dong giua cac sp )
=> it pho bien hon tuy nhien cung co nhung ung dung nhat dinh
Clustering ( phan cum): dung trong bai toan truc quan hoa du lieu thanh nhung nhom khac nhau
        1. Customer clustering
        2. Data visualization

Association ( ket hop):
        1. Recommendation System





Reinforcement learning ( hoc tang cuong): nhieu khi k hoc , mang rat kho "kho tim viec vi rat it cong ty tuyen"
        1. Game theory
        2. Autonomous cars



trong deep learning cung co 1 tu duoc goi la hoi quy la: recurrent
tuy nhien tu hoi quy deu khong the hien ro ban chat cua regression hay recurrent
de quy la recursion: vi du nhu bai toan fibonacy

nhieu nguoi de bi nham giua classification ( phan loai) va clustering (phan cum):
classification: su dung labelled data de huan luyen, output du doan co the dung hoa sai tuy nhien labelled data phai dung
clustering: su dung unlabelled data de huan luyen

VD ve classification:
gia su chung ta dua cho 1 dua tre con 1 tui do choi va bao chung phan loai hinh tron ra hinh tron hinh vuong ra hinh vuong thi dua tre co the duoc hieu la model, cho do choi la data tuy nhien
khi chung ta ngoi do va dua tre bao gio len 1 mon do va bao do la hinh vuong , chung ta bao dung thi do la labelled data (du co the do kp la hinh vuong thi khi co chung ta giam sast thi du lieu do sau khi loc duoc goi la labelled data)
va sau su huong dan cua chung ta dua be da loc cho do choi dung voi cac hinh thi do goi la classification

VD ve clustering:
cung la chung ta dua cho dua tre con 1 tui do choi tuy nhien chung ta k phan biet giup chung la hinh gi (unlabelled data) va chung ta chi bao no phan chia ra 3 cum, roi chung ta di choi va de ke dua tre tu phan loai
khi chung ta ve dua tre da phan loai thanh 3 cum ( co the da phan loai hinh vuong vao hinh vuong cac hinh khac vao voi nhau ), co the y nghia ban dau chung ta muon dua tre phan chia do choi theo hinh dang nhung no lai phan chia theo chat lieu hoac mau sac, no van dam bao la do choi trong 1 cum la tuong dong nhau
nhung k dung voi y nghia cua minh
1 VD de hieu hon
minh la nhan vien trong sieu thi va sieu thi yeu cau minh phan loai data khach hang thanh 2 nhom la khach hang thuong va khach hang VIP
neu nhu chung ta co tap du lieu mua ban tu (labelled data) truoc thi co the se de dang phan loai dau la khach hang VIP dau la khach hang thuong day goi la classification va output co the giai thich duoc ket qua
tuy nhien neu chung ta khong co thi rat co kha nang mo hinh se phan loai ra 2 nhom co the la nam 1 ben nu 1 ben hoac la gia 1 ben tre 1 ben va dieu do khong dung voi muc tieu ban dau la phan loai khach VIP hay khong VIP ( clustering) va output khong the giai thich duoc ket qua

supervised learning va unsupervised learning thi input la data, va mo hinh huan luyen cua hai mang tren duoc goi la model
tuy nhien khi den voi reinforcement learning thi  mo hinh huan luyen duoc goi la agent, reinforcement la noi ma cac agent tuong tac truc tiep voi moi truong xung quanh no, cac agent se lam ra cac hanh dong de tuong tac trong 1 moi truong nao do va moi hanh dong ma agent lam thi moi tuong se gui lai feedback cho agent ,
feedback nay co the la positive neu hanh dong cua agent la tot va negative neu hanh dong cua agent la xau , sau do agent dua vao feedback nay de cai thien hanh vi trong tuong lai de lam sao no nhan duoc cang nhieu positive feedback ( positive reward) , nhan cang it negative feedback (negative reward/ penalty)

1 mo hinh noi tieng ve AI trong cong dong la OpenAI 5 , o day sd 5 neural network de choi dota va hoan toan choi thang con nguoi
hai cong ty dong gop nhieu cho mang reinforcement learning la openai va deepmind ( deepmind sau duoc google mua lai )

mang lai giua supervised learning va unsupervised learning la semi supervised learning(hoc ban giam sat) , huan luyen model co su dung labelled data va unlabelled data ,

supervised learning
1. labeled data ( du lieu co danh nhan )
thoi gian danh cho data se nhieu hon danh cho nghien cuu mo hinh vi hien nay mo hinh gan nhu da duoc xay dung day du roi , minh chi can goi ra thoi
su khac biet giua cac cong ty la data, ben nao nhieu data hon thi se vuot troi hon
dau lieu dang bang(tabular data) se co nhieu dong nhieucot , moi hang duoc goi la sample/item/record, moi 1 sample la toan bo thong tin ve doi tuong
moi hang duoc goi la feature(dac trung)/attribute , ngoai tru cot cuoi (co bang cot cuoi la ten la outcome thi cot do kp feature hay attribute)
cot label (target) : cot duoc danh nhan ( bien unlabeled data thanh labeled data) , khi huan luyen model chung ta se cho no cot label(target) tuy nhien sau do model phai tu hoc duoc va du doan(predict) duoc khi su dung trong thuc te

1 sample se duoc tach ra thanh 2 phan :input dau vao duoc goi la: feature vector va label la : corresponding label (target)

neu lay hieu sample thi phan feature vector doi thanh feature matrix (x) va phan corresponding label( target) doi thanh label/target vector(y)

model training( huan luyen mo hinh cho supervised learning )

feature vector   ->   model   -> prediction and label

co the coi model la blackbox , khi co du lieu dau vao gia su la ho so hoc sinh ket qua tra ve du doan(prediction) hoc sinh co duoc hoc sinh gioi hay khong, va no co the check kq voi label (target) va duoc the hien boi gia tri loss value
loss value the hien su sai lech giua thuc te va du an , neu loss cang be thi du an va thuc te cang sat nhau ( day la dieu tot) con loss cang lon thi du an va thuc te cang cach xa nhau ( dieu nay k tot)
VD de hieu:
gia su co giao giao bai tap ve nha ( feature vector) , minh la nguoi lam bai (model) , ket qua cua bai tap minh lam ra (prediction) ,khi co giao cham diem co giao se so sanh ket qua cua minh voi ket qua cua co (label/target), neu ket qua cua minh cang it ket qua sai voi cua co (loss value be) thi chugn to minh hoc tot, con ket qua sai nhieu voi ket qua cua co (loss value lon) thi minh hoc chua tot

tuy nhien ben tren chi la mo hinh co input la 1 sample , tuy nhien trong thuc te khong ai huan luyen mo hinh ma chi dua vao 1 sample

mo hinh huan luyen cho matrix

feature maxtrix(x)      ->       model     -> prediction and label
                                     |
                                     |
                                   update          <-    loss value

khi co loss value se ngay lap tuc update cho model , de sau neu gap truong hop nhu the model se cho ra ket qua dung

trong thuc te neu co 1000 sample , sau khi dua het vao trong model va update cho model xong , ta lai phai dua 1000 sample do vao model 1 lan nua de kiem tra xem output dung chua
epoch : la 1 lan chung ta dua toan bo du lieu vao trong model
cu 1 lan dua het du lieu vao mo hinh duoc goi la 1 epoch
huan luyen deeplearning se gom nhieu epoch

Loss function ( ham mat mat): la thanh phan quan trong trong machine learning va deep learning, la cong cu de danh gia xem du doan cua mo hinh voi thuc te la gan hay xa nhau , no duoc tinh toan dua tren prediction va actual label , loss function chi dung cho regression
loss function se co 2 dang la L1 loss va L2 loss , L1 va L2 the hien bac cua sai so
L1 loss:
Loss= sigma | y prediction - y actual | / n(sample)
sigma : tong cua 1 day so VD: sigma cua i chay tu 1-5 = 15
cac ten goi:
- Least Absolute DEviatons (LAD)
- Absolute error
- Mean of these absolute errors

cach tinh L1 Loss: tinh tong sigma cua tri tuyet doi y prediction - y actual roi chia cho so sample
VD : co 10 sample : L1 loss = tong sigma cua 10 y prediction - y actual roi chia cho 10
loss khong bao gio am , nen moi co dau tri tuyet doi




L2 loss:
Loss = sigma(y prediction - y actual) **2 / n(sample)
cac ten goi:
- Least square errors (LS)
- Squared error
- mean of these squared errors

L2 loss tap trung vao cac sai so lon , do L2 loss co binhh phuong, muc dich cua mo hinh la toi thieu hoa ham loss, vay nen L1, L2 cai nao lam cho loss tang nhanh nhat thi mo hinh se tap trung vao do

VD: du doan gia nha
o L1 loss du doan 11 ngoi nha, tuy nhien sai so o 10 ngoi nha dau la 1trieu/ ngoi nha , do nghiem trong se tuogn duong voi do sai so cua can nha so 11 la 10 trieu dong

o L2 loss 1 du doan sai so 10 trieu dong se nghiem trong = 100 sai so 1 trieu , sai so o L2 loss se duoc binh phuong len , mo hinh dung L2 loss tap trung vao sai so lon
do la con dao 2 luoi, giup cho mo hinh tranh khoi sai so qua lon, giup cho mo hinh neu co sai thi sai so it, mo hinh focus vao sai so lon
tuy nhien nhung sai so lon nay con den tu outliers ( nhung du lieu khac biet lon so voi cac du lieu con lai )
noi chung L2 loss la con dao 2 luoi, mat tot la no se giup cho mo hinh giam thieu sai so lon, tuy nhien mat xau la no chi tap trung vao cac outliers ma bo qua cac sample quan trong -> performance giam , khong dam bao toan bo
Loss function khong dung de kiem chung ma dung de toi thieu hoa mo hinh, dung de update cho mo hinh
muon de moi sample deu duoc de y tuong duong nhau thi dung L1 loss, neu muon k co sai so lon thi dung L2 loss
khi di lam thi thu ca 2 loss function
neu da loc va loai bo duoc outliers thi dung l2 loss toi uu hon
loss = 0 la model du doan dung het
nhin chung L2 se lon hon L1 nhung trong truong hop sai so lon, con neu sai so nho thi L1 lon hon L2
trong do thi : truc hoanh (ox ) = prediction - actual
                truc tung ( oy) = gia tri loss tuong ung


phan chia dataset
khi co 1 bang du lieu , chung ta se khong bao gio dung tat ca du lieu do de huan luyen mo hinh
ma khi huan luyen can chia nho data ra
khi co 1 bo data, ta se chia bo data do ra thanh nhieu bo nho khac nhau,theo tieu chuan se chia 1 bo data thanh 3 bo nho khac nhau la: training set, validation set, test set
ly do tai sao k su dung het data de training model vi neu su dung het data va muon test lai model thi k co data de test
training set: set quan trong nhat vi day la bo huan luyen mo hinh , set nay la lon nhat, co khi lon hon 2 set kia cong lai , loss se duoc tinh dua vao cai prediction cua mo hinh tren training set so sanh voi actual va loss dung de update mo hinh
validation set: duoc dung trong qua trinh huan luyen trong 1 vai thoi diem co dinh ( VD la o cuoi 1 epoch) , qua trinh model tuong tac voi validation set tuong tu voi training set tuy nhien , loss value khong duoc dung de update model, validation giup ta kiem tra model co dang di dung huong hay khong, neu dang di dung huong thi loss value se co gia tri be con nguoc lai neu model chua di dung huong thi loss value se co gia tri lon, loss value o day duoc dung de theo doi tien do qua trinh hoc cua model, chu k dung de update model
test set: duoc dung khi qua trinh huan luyen mo hinh ket thuc, la khi ta k con update mo hinh nưa , day se la data de chung ta danh gia performence cua mo hinh
co the hieu training set, validation set, test set nhu sau
training set : se la cac bai tap ma co giao giao cho hoc sinh tren lop, hoc sinh se lam bai so sanh ket qua voi co va cap nhat kien thuc moi cho ban than
validation set: se la bai kiem tra 1 tiet hoac bai kiem tra giua ki, day se la bai de danh gia xem kien thuc hoc sinh dang hoc co di dung huong hay khong, va khong the update kine thuc ban than qua bai nay
test set: day se la bai thi THPTQG la 1 bai de kiem tra chung tat ca cac mo hinh xem da chay dung chua , danh gia performence sau khi huan luyen

khi chia ti le cua moi doi tuong trong cac set phai dung voi ti le tren tong data
vi du : co 1 bo data ve cho va meo trong do ti le cho chiem 3 phan va meo chiem 1 phan , vay trong training set, validation set, test set ti le nay cung can duoc dam bao

khi chia thanh 3 set tren nguoi ta can dam bao: nhung dac trung, dac diem tren 3 set tren phai tuong duong nhau, giong nhu bai hoc, luyen tap hang ngay phai phan anh duoc 1 phan nao do cua bai thi ( k the nao hoc 1 dang ma thi 1 kieu duoc)
chinh vi vay khi chia thi distribution trong 3 set phai tuogn dong voi nhau , co nhung ty le chia pho bien 60% ( training set)-20%(validation set)-20%(test set), hoac co cach chia khac la 70-15-15 hoac 70-20-10 , thuong nguoi ta hay chia ti le data cua validation set = ti le cua test set
khi co cang it du lieu thi chia data cho training set cang nhieu , neu co nhieu data thi co the dung ti le 60-20-20 , co it data thi chia 80-10-10
the nao la it data va nhieu data: viec it hay nhieu con phu thuoc vao nhieu yeu to, se k co con so cu the, ma no phu thuoc vao tuong quan giua so hang va so cot gia su 1000 hang voi 2 cot la nhieu nhung 1000 hang voi 100 cot la it
overfitting: la kieu mo hinh khi huan luyen rat tot nhung khi test lai rat toi
de nhan ro duoc dieu nay trong qua trinh huan luyen thi trong qua trinh huan luyen performence cua model ngay cang phai tang len , loss value ngya cang phai be di , tuy nhien neu loss tren training set giam ma loss tren validation tang thi do la dau hieu cua overfitting
validation set co tac dung:
- kiem tra xem mo hinh co dang di dung huong hay khong
- kiem tra xem co bi overfitting hay khong
- ap dung ki thuat early stopping ( dung truoc thoi han toi muon ) : co the dung truoc so luong epoch ban dau dat ra. VD: toi dat muc tieu la 1 nam hoc de thi IELTS, tuy nhien khi hoc xong 6 thang , 3 thang lien tiep lam bai kiem tra va band diem khong tang len, toi quyet dinh dung hoc va di thi luon, do neu hoc nua thi band diem van se dung o muc do, cung nhu model neu performence cua model khong the tang len nua co nghia la cuoc huan luyen da cham dinh va co the di den buoc test

co 1 phuong an khac duoc goi la k-fold cross validation: nhu binh thuong chung ta se co 3 set la training set, validation set, test set
tuy nhien chung ta co the lam nhu sau, bo test set la bo bat buoc phai co de kiem tra performence cua mo hinh vay nen co the loai bo nay ra va chung ta con 2 bo la training set va validation set
o bo validation set se la bo kiem tra xem mo hinh co di dung huong hay k va khong co tac dung update cho mo hinh vay chung ta co the su dung k-fold cross validation
Gia su chung ta co so k bang 4, chung ta chia training set + validation set thanh 4 phan va chia thanh 4 lan
chia :
traininig       training      training      validation

sau khi chia thanh 4 lan thi chung ta se lam nhu sau
lan 1: training     trainning     training    validation
lan 2: training     training      validation  training
lan 3: training     validation    training     training
lan 4: validation   training     training    training

sau khi chia thanh 4 lan nhu tren chung ta se co cac loss khac nhau va chi can cong tong chia trung binh la duoc
cach tren giup chung ta khong can chia cung bo training va bo validation ma chung ta co the linh hoat bo validation -> lam cach nay thi se toi da hoa data cho training set do moi sample deu duoc tham gia vao qua trinh training -> cach nay dung khi it data qua va can toi da hoa data de training

cac bai toan trong supervised learning

1, classification (phan loai) ( gia tri huu han )
- Binary classification
  + Fraud detection

  + Email spam detection
  + Dianostics

- Multiclass classification
  + Animals
  + Fruits
  + Flowers

o hai muc tren thi moi sample chi co 1 label thoi
dang nang cao trong classification
1 sample co the co nhieu label
- Multilabel classification


cach danh gia 1 mo hinh (machine learning) cho bai toan classification
accuracy: ti le du doan dung / tong so du doan
accuracy de tinh tuy nhien no kp luc nao cung mang lai nhieu thong tin
trong thuc te , co luat bat thanh van , neu data mat can bang (gia su la binary , se co data la da so va co data la thieu so , thi thuong nguoi ta se quan tam den thieu so hon ), neu data can bang thi khong sao con neu data mat can bang thi nguoi ta se quan tam den thieu so hon
gia su neu co 1 mo hinh chuan doan xem nguoi ta co bi ung thu hay khong va ti le nguoi bi ung thu chiem ti le nho thi nguoi ta se quan tam den ti le do hon la ti le nugoi khoe manh, va luc do accuracy khong phan anh duoc dieu gi ca
accuracy khong tinh rieng cho tung class ma tinh chung

metrics thay the cho accuracy  va dnah cho du lieu mat can bang :
classification metrics : chung ta se chon ra class minh quan tam va de no la class positive va class con lai la negative
sau do se ve confussion metrics : no se co dang 2 hang 2 cot, hang la actual label va cot la predict label , du doan cua mo hinh (predict) se roi vao 1 trong 4 loai
t1: neu du doan cua predict label la positive va du doan cua actual la positive thi no se thuoc loai true positive
t2: neu du doan dua ra la positive ma thuc te la negative thi se la False Positive (Type I error)
t3: du doan cua predict label la negative nhung actual la positive thi se la False Negative ( Type II error)
t4: du doan cua predict label la negative va actual cung la negative thi se la True Negative

confussion metrics chi co 2 class la predict class va actual class


Phan tich gia tri trong tung loai : VD ve True Positive , o ve tren se bao gom 2 chu la True      va       Positive    , xet o ve Positive, de xac dinh no la positive hay negative no phu thuoc vao du doan cua mo hinh , neu mo hinh du doan la ve positive thi dang huong den class positive neu du doan ve negative thi se huong ve class negative
con ve ve True , de xac dinh no la true hay false , neu du doan va thuc te giong nhau no se la true con neu no khac nhau se la false


        metrics                      Cong thuc                               Y nghia                                    De hieu

1       accuracy                    (TP + TN)/ALL                            Do chinh xac tong quat                     tong so luong du doan dung / tong so luong du doan ( no k phan chia negative hay positive)
2       precision                   TP/(TP+FP)                               do chinh xac doi voi class positive        chi quan tam den class positive va trong nhieu truong hop class positive la class thieu so
3       recall                      TP/(TP+FN)                               do bao phu doi voi cac du doan ve class    so luong sample dung ma model tim duoc ra trong du lieu thuc te
                                                                             positive
4       F1 score                    (2*precision*recall)/(precision+recall)  trung binh dieu hoa giua precision va recall


gia tri cua accuracy, precision, recall, F1 score deu la tu 0->1, cang to thi cang tot
precision va recall la 2 gia tri nguoc nhau , neu tang precision thi recall giam va nguoc lai => khong bao gio tang dong thoi duoc ca precision va recall

cach lam viec , nen xac dinh bai toan can dung precision hay recall de dieu chinh predict cua model dung voi huong do, neu khong the nao xac dinh dudoc 1 trong 2 cach tren thi su dung F1 score, khong bao gio duoc su dung F1 score lam phuong an dau tien


Hieu ro hon ve precision
gia su positive la con cho (a dog), TP + FP co nghia la tong so lan model dua ra du doan ve con cho

hieu ro hon ve recall
gia su positive la con cho (a dog), TP + FN co nghia la thuc su co bao nhieu con cho (actual)


Gia su : minh moi crush di an va muon toi uu quan an ngon thi nen chon precision hay recall
Dap an: nen chon precision ( toi uu do chinh xac )
tai sao lai chon precision ma k chon recall, boi vi muon recall cao thi tren dia ban ha noi co bao nhieu quan an phai cho vao het ( ke ca quan ngon va khong ngon ), vay thi neu chia ti le ra de lay thi co xac suat lay phai quan khong ngon , vay nen recall la khong hop ly
con chon precision thi no se chon ti le chinh xac voi class positive la quan an ngon , tu do se cho ra ket qua co quan an ngon cao hon

khi lam thong ke thi F1 score rat dep tuy nhien trong thuc te khong su dung duoc may ma chu yeu dung recall va precision

se co cac muc do trong data: can bang , mat can bang, rat mat can bang
mat can bang : ti le class da so voi thieu so duoi 10 lan
rat mat can bang :  ti le class da so voi thieu so hon 10 lan

muon tang precision , chi can tang vong kiem tra va co su chat che hon
muon tang recall, noi long dieu kien kiem tra ra
trong linh vuc y te , nguoi ta uu tien recall,
khi di lam can uu tien den tam ly khach hang
trong linh vuc luat phap se uu tien precision


neu co nhieu hon 2 class , gia su co 3 hoac 4 hoac nhieu hon ve so class
thi chung ta se cai nao quan tam hon la positive con nhung cai con lai la negative

4 cach: accuracy , precision, recall, F1 score chi dung o 1 muc nao do , vi input va sample va output la muc diem, muc diem se chay tu 0 -> 1, 0 la negative, 1 la positive , 0.5 la muc o giua neu tren 0.5 thi la positive, duoi 0.5 la nrgative tuy nhien neu thay doi nguoong moi
F1 score la ti le 1:1 giua precision va recall
no co ca F2 score va F0.5 score

neu class quan tam la da so thi dung accuracy con neu la thieu so moi lam nhung dang khac

trong khoang gia tri tu 0->1 nhu ben tren co the dat 1 nguong la 0.5 lam moc, neu tren 0.5 thi gan positive va duoi 0.5 thi gan negative
tuy nhien neu muon dat nhieu moc hon nhu 0.1, 0.3, 0.6,... thi nen dung metrics nao


(phan nay can xem lai )
metric nang cao                                                 Cong thuc
1, True positive rate (= recall)                                TP/(TP+FN)
2, False Positive Rate                                          FP/(FP+TN)

Theo tinh thuc te: VD nguoi bi ung thu la positive va nguoi khoe manh la negative
thi False positive rate la ti le (tong so lan) du doan nguoi khoe manh bi du doan ung thu
True positive rate va False positive rate ti le thuan voi nhau, tang cung tang giam cung giam
ve 2 metric tren he truc toa do xOy, hoanh do la False positive rate, tung do la True positive rate
dau tien se dat moc nho nhat la 0.0 , di chuyen dan cac moc len la 0.01, 0.02,....., 0.99, 1.0 o moi moc do se tinh gia tri cua True positive rate la bao nhieu va False positive rat la bao nhieu
moi khi cham duoc mot diem thi se dich len nguong moi, sau khi cham het thi se noi tat ca cac diem lai voi nhau va duong thang do duoc goi la Receiver Operating Characteristics curve (ROC curve)

khi model co gia tri = 0 thi diem do se nam o goc tren cung ben phai
gia su neu model = 0 thi co nghia model du doan ai cung bi ung thu, va true positive rate = 1 ( recall la tim ra nguoi ung thu ma ai cung ung thu thhi gia tri = 1), false positive rate = 1 ( tat ca nguoi khoe bi chuan doan ung thu )
khi tang nguong len thi true positive rate va false positive rate se giam , vi neu theo vi du tren neu tang nguong len thi se bi lot mat may nguoi co dau hieu nhe cua ung thu nen recall bi giam, va dong thoi so luong nguoi khoe cung se giam nen false positive rate cung giam
ROC curve se cho goc nhin tong quat ve performance cua model tren nhieu nguong khac nhau
ROC curve se bat dau o goc tren cung ben phai va ket thuc o goc duoi cung ben trai
diem hoan hao cho mo hinh ( mo hinh du doan khong bao gio sai ) la true positive = 1 va false positive = 0 , khong bao gio dat duoc mo hinh nay
diem perfect classifier la true positive rate= 1 va false positive rate = 0 , va di tim diem nao cang gan diem perfect classifier thi model se co xacs suat prediction lon
lam cach nao de xac dinh diem do, chugn ta se ve cac hinh tron dong tam , voi tam la perfect classifier va khi xuat hien diem tiep xuc giua duong tron va ROC curve thi diem do la diem can tim , sau do giong diem do xem gia tri true positive bang bao nhieu va false positive bang bao nhieu, tu do di tim nguong co gia tri tren
gia su neu co 2 mo hinh va co 2 ROC thi se xem ROC cua mo hinh nao nam tren ROC cua mo hinh kia trong phan lon thoi gian thi day la mo hinh tot hon
duong random classifier,    duogn ROC cang nam tren duong random classifier thi cang tot
trong thuc te duogn ROC se zic zac rang cua  chu khong muot ma

neu co nhieu mo hinh va co nhieu duong ROC thi ta se lay tam la goc tren cung ben trai sau do se duong tron dong tam diem tiep xuc giua duong tron va ROC cua mo hinh nao xuat hien dau tien thi mo hinh do se tot hon

nhuoc diem cua ROC:
neu nhu Recall, accuracy, precision , f1 score la cac con so thi se de dang so sanh voi nhau , tuy nhien ROC lai la cac duong ve nen se kho so sanh voi nhau

cach so sanh giua cac ROC: so sanh dien tich duoc tao ra boi ROC va truc hoanh (AUC : Area under the ROC curve )  , AUC cang cao -> duong ROC cang gan voi diem perfect classifier
AUC cua random classifier la 0.5




2, REgression (hoi quy) (gia tri vo han)
- House price estimation
- Stock prediction
- Temperature forecast


cac danh gia mo hinh trong supervised learning
regression :

dung 2 phuong phap
mean absolute error = 1/N x sigma chay tu 1 -> N x | y prediction - y actual |

Root mena squared error ( RMSE) =   sqrt(1/N x sigma chay tu 1 -> N x ( y prediction - y actual ) **2

ca hai cai tren deu la danh gia truc quan sai so giua thuc te va du doan

machine learning pipeline (cac buoc xay dung mo hinh machine learning ) bao gom 7 step
step 1: Data collection : thu thap du lieu
step 2: statistics : hieu du lieu thong qua thong ke
step 3: Data preprocessing : Tien xu ly du lieu
step 4: Data visualization : Truc quan hoa du lieu
step 5: Model building : Xay dung va huan luyen mo hinh
step 6: Model evaluation : danh gia mo hinh
step 7: Model deployment : Trien khai mo hinh

phan tich tung buoc
I.  step 1: Data collection
day se la phan khong duoc dong vao neu van con dang di hoc, tuy nhien khi di lam day se la 1 trong nhung phan can xu ly nhiue nhat, voi moi yeu cau cua cap tren hoac cua khach hang la muon xay dung 1 mo hinh du doan gia nha, hoac du doan benh nhan co bi benh hay khong
neu cong ty co mot doi ngu ve data engineer roi thi chung ta co the su dung data tren cloud va may man hon neu no la labeled data thi cang tot con neu ma no kong phai labeled data va toi te hon la chung ta phai tu di tim kiem data
chung ta se can danh nhan cho du lieu de chuyen tu unsupervised learning sang supervised learning, co the di hoi nhung nguoi trong linh vuc do ( nhu du doan benh nhan co ung thu khong thi cam data den hoi bac si ), hoac thue 1 ben cong ty thu 3 de hoc xu ly

trong thuc te khong phai model chi can train 1 lan ma mang di deploy duoc mai ma can train lai sau 1 khoang thoi gian ( vi du 1 model ve linh vuc bong da, khi trien khai mo hinh vao mua he no se co nhung dac diem thoi tiet khac, tuy nhien khi den mua dong dac diem thoi tiet se khac vi vay chung ta can train lai mo hinh de no phu hop voi dieu kien thoi tiet do )
trong thuc te khoang 1 quy hoac nua nam se can train lai mo hinh 1 lan de model update voi du lieu moi



II.  step 2: Statistics
Sau khi co du lieu can ngoi lam thong ke , de co goc nhin ve du lieu do , muon mo hinh hieu du lieu minh can hieu ve du lieu truoc , xem dang du lieu la gi, xem du lieu co bao nhieu hang nhieu cot

III.  step 3: data preprocessing
data preprocessing la dua du lieu tu dang may moc khong hieu duoc thanh dang may moc co the hieu duoc, ke ca data ban dau o dang du lieu may moc da co the hieu duoc  chung ta van can data preprocessing de dua gia tri ve dai gia tri giup minh hoc thuat hon ( Vd hoi di hoc co rat nhieu sach vo tuy nhien se co nhung sach vo hop voi minh va co nhung sach vo khong hop voi minh)
-> can bien doi ve dang data de hoc hon, phan nao kho hoc thi bien doi ve dang de hoc con neu khong bien doi duoc thi delete data do di -> giup mo hinh hoc duoc data va hieu duoc data

IV.   step 4: Data visualization
truc quan hoa du lieu : giup cho nguoi khac doc co the hieu nhung thu ma minh muon truyen dat
trong mang data co 3 role : data engineer, data scientist, data analyst. Trong do data analyst can muc do cao hon la xay dung cac dashboard

trong thuc te khong nhat thiet phai lam theo cac buoc la : statistics -> data preprocessing -> data visualization ma chung ta co the linh hoat thay doi cac buoc voi nhau

4 buoc tren thuoc ve data

V.   step 5: Model building
thuc te la k can xay dung mo hinh ma tim thu vien co dang mo hinh do va goi no ra, chung ta can tim thu vien nao co mo hinh dung voi muc dich chung ta can va goi mo hinh do ra, sau khi da co mo hinh va bo data phu hop thi ta se huan luyen mo hinh

VI.  step 6: Model evaluation
huan luyen xong can kiem tra xem performance cua mo hinh co dung hay khong

VII.  step7: Model deployment
se can biet mo hinh duoc trien khai trong thuc te nhu the nao, phu thuoc nhieu yeu to khach quan va chu quan




Di vao chi tiet

Step2: Statistics
buoc nay se giup chung ta co cai nhini tong quan ve data va hieu data hon, o buoc nay thi co the khong can dua ra so lieu gi cu the ma can nhin tong the xem data dang huong ve doi tuong va van de gi , bao nhieu hang nhieu cot, minh co nhung thong tin gi

tat ca cac features va target deu la numeric data
co 2 features la float, con lai la int


khi lap trinh co 1 vai thu vien ho tro giup cho viec lam viec voi data tro nen de dang hon: nhu du lieu dang bang
neu lam data scientist thi da so se lam viec voi du lieu dang bang

thu vien lam viec voi du lieu dang bang (tabular data): thu vien pandas(pd)
khi su dung thu vien pandas thi co su dung duoc kiem tra loai du lieu bang 'dtypes'

trong pandas co 1 ham la ham describe() : ham mo ta
no se cho chung ta xem 1 vai thong ke don gian ve 1 vai cot

mean (gia tri ki vong ): la gia tri trung binh cua 1 bien ngau nhien
std (standard deviation ): do lech chuan : muc do phan cua cac gia tri xung quanh gia tri kì vong
VD cua std: gia su trong 1 lop co 50 hoc sinh , tong diem trung binh (mean) la 7 diem tuy nhien do chi la diem trung binh cua ca lop con diem so cua mn dao dong tu bao nhieu cung can chi ra, gia su diem mn dao dong tu 6-8 diem thi diem trung binh cung la 7diem, ma diem moi nguoi dao dong tu 5-9 diem thi diem trug binh cung la  7 diem
std cho ta bt muc do phan tan cua data xung quanh gia tri ki vong, neu std be thi cac gia tri thuc te o gan gia tri ki vong, neu std co muc dao dong lon thi cac gia tri dao dong lon xung quanh gia tri ki vong
<phan ghi tiep theo ghi trong so>

-------trong bai toan classification ta con can quan tam den ti le giua cac class , chung ta can xem ti le giua cac class co gan bang nhau hay khong hay la class nay nhieu sample hon class kia it sample hon , buoc nay chung ta se di tinh category distribution (phan bo cua cac loai)

Step 3.1 : Handle missing or invalid values
step1: Handle missing or invalid values: xu ly data thieu hoac sai
step2: Remove outliers : Loai bo outliers
step3: Data transformation : bien doi du lieu
step4: Remove multicollinearity : loai bo da cong tuyen

step1: Handle missing or invalid values: voi invalid values kha de fix, ta chi can tim dung noi thong bao data loi va sua lai ve dung dinh dang la duoc
tuy nhien ve phan missing values (data bi khuyet): neu trong tabular data co du lieu bi khuyet thi khi dua data vao trong model thi model se khong chay duoc , i model yeu cau tat ca gia tri dua vao deu phai co values , co cach giai quyet cho model khi data bi missing values tuy nhien chung ta nen tien xu ly du lieu truoc khi dua vao model de co the hien thi chinh xac y dinh cua ta

neu ti le data missing it thi ta co the drop luon (thuong thuong nguoi ta lay muc 5%, neu tong so luong hang co so missing duoi 5% thi co the bo ) tuy nhien voi du lieu dac biet thi k drop duoc
tuy nhien neu ti le >5% va nam vao nhung sample dac biet thi neen dien gia tri trung vi ( median)  thay vi gia tri trung binh(mean) vi gia tri trung binh bi phu thuoc vao cac gia tri outliers
neu co outliers nen loai bo no di de tranh su phan tan cua model vao do va bo qua nhung sample con lai
trung vi khong phu thuoc vao gia tri ma phu thuoc vao vi tri , thuong outliers se o min hoac o max nen lay median thi se tot hon
tuy nhien khong phai luc nao cung lay trung binh va trung vi, chi lay duoc hai gia tri nay neu kieu data la numeric feature

neu la dang category feature thi khong dung duoc mean va median , thay vao do chung ta se co nhung cach fill nhu sau:
cach 1: co the fill la "khong xac dinh"
cach 2: dien gia tri co ti trong it nhat trong tabular data
cach 3: dien gia tri pho bien nhat / gia tri xuat hien nhieu nhat dien vao

neu lay gia tri cua sample o tren dien cho o trong o duoi thi se co van de xay ra la : neu doi vi tri cua cac data trong bang thi gia tri cua sample trong cung se bi thay doi -> dieu do dan den loi ve thong tin
neu lay gia tri o sample tren hoac sample duoi de  dien cho sample trong thi se xay ra loi vi thu tu data trong tabular la ngau nhien, khong co vi tri cu the

trong thong ke co 3 gia tri thong ke co chu "m" o dau : mean, median, mode(la gia tri xuat hien nhieu nhat)
min, median dung cho numeric feature
mode dung cho categorical feature

**luu y : neu so luong missing values it duoi 5% thi co the drop, con neu > 5% va thuoc vao sample dac biet thi co the fill bang median, men - neu la dang numeric feature va mode - neu la categorical feature

step2: Remove outliers : loai bo outliers
ouliers la nhung gia tri khac biet voi cac thanh phan con lai, va khi huan luyen model, no se phan tan 1 phan model tap trung vao no va bo qua su giam sat vao cac sample khac
outliers khong phan anh da so data
tuy nhien co nhung ham mat mat (loss function) duoc thiet ke de it chiu anh huong tu outliers , se co nhung truong hop outliers la nhung thu chung ta quan tam va khong the loai bo no
VD: trong truong hop predict benh nhan ung thu, benh nhan ung thu thuoc class it hon class nguoi khoe manh va chi so cua benh nhan ung thu cung khac biet voi cac chi so cua nguoi binh thuong, trong truong hop nay co the goi do la outliers tuy nhien lai khong the loai bo no vi ta dang xay dung mo hinh du doan nguoi bi ung thu ma lai bo nhung data outliers di thi khong con data de du doan nua
nhin chung trong nhieu truong hop outliers la nhung phan khong quan trong va khac biet voi cac phan con lai
-> ta xay dung mo hinh de du doan dung trong phan lon chu khong phai 1 mo hinh du doan dung trong 1 vai truong hop

khi di lam thi se lam ca 2 model 1 model loai bo outliers va 1 model khong loai bo outliers , model nao co performance tot hon thi su dung

step3: Data transformation: Bien doi du lieu
bien doi data tu dang con nguoi hieu duoc sang dang may moc co the hieu duoc,

step3.3: tien xu ly du lieu dang numeric features
mai sau khi lam viec trong tabular data kieu gi cung co 1 vai cot numeric features, theo ban chat thi dang so thi may moc co the hieu duoc nhung chung ta van can tien xu ly data, trong numeric features co nhung cai scaler ( dai gia tri - thang chia)
nhung cot gia tri se co nhung range khac nhau , scaler khac nhau , khi co nhung thu khac nhau nhu the may moc nhin vao se co nhung thu tu uu tien khac nhau , thuc te model se tap trung su uu tien vao nhung cot co dai gia tri lon neu cot do la numeric feature
vi sao model uu tien vao nhung cot co dai gia tri lon

VD: trong khong gian 2 chieu xOy, co truc hoanh (Ox) la khoang cach di bo cua 1 nguoi ( don vi: m), truc tung (Oy) la khoang cach di xe may ( don vi: km), tren khong gian hai chieu co 2 diem A (1000, 1) va B (2000, 2)
khoang cach AB : d(a,b) = sqrt((xa - xb)**2 + ( ya - yb)**2), gia tri phu thuoc o day se la truc hoanh , do dai gia tri o day lon hon, mac du ve ban chat thi truc hoanh va truc tung la nhu nhau ( 1000m = 1km, 2000m = 2km) tuy nhien voi dai gia tri lon hon thi chung ta se quan tam nhieu den truc hoanh hon va mo hinh cung vay , voi dai gia tri lon lon thi mo hinh se quan tam nhieu hon

neu chung ta muon khi mo hinh nhin vao cac features va doi xu voi cac feature nhu nhau chu khong phai uu tien cho cac feature co dai gia tri lon thi chung ta can phai tien xu ly data
chung ta can dua cac dai gia tri ve chung 1 dai gia tri de mo hinh co the nhin nhan cac features 1 cach cong bang

Tien xu ly data dang so co rat nhieu cach khac nhau, o day chung ta tim hieu 2 cach :
1. MinMax_Scaler ( tien xu ly chung dua vao gia tri nho nhat va gia tri lon nhat ):
    mac dinh feature_range (0,1): min= 0, max = 1
    Cong thuc : X_std = (X - X.min(axis = 0)) / (X.max(axis = 0) - X.min(axis = 0))
    trong do :
        X: gia tri goc ban dau
        X.min(axis = 0): gia tri nho nhat
        (X.max(axis = 0) - X.min(axis = 0)): hieu cua gia tri max va gia tri min

=> Bien doi data ve dai gia tri tu 0 den 1
=> uu diem cua MinMax_Scaler la don gian tuy nhien no cung co nhuoc diem: no qua phu thuoc vao 2 phan tu la min va max nen neu co xuat hien outliers no se khien viec bien doi bi thay doi hoan toan
neu nhu co ton tai outliers thi thuong outliers se la min hoac max hoac ca min va max => dieu do dan den viec bien doi se bi thay doi hoan toan


2. Standard_Scaler: (dua theo phan phoi chuan)
    Cong thuc : z = (x-u)/s
    trong do :
    x: gia tri goc
    u: gia tri ki vong (mean)
    s: do lech chuan (std)
    z se co gia tri ki vong = 0, do lech chuan = 1

uu diem cua Standard_Scaler: it bi anh huong boi outliers
neu nhu trong MinMaxScaler, outliers co the la min hoac max, thi outliers co the quyet dinh duoc phep bien doi do, nhung StandardScaler phai tinh gia tri trung binh (gia tri ki vong), ke ca co outliers thi no cung chi la 1 sample vay nen muc do anh huong cua outlier cung se it hon
=> Hau nhu bien doi gia tri xong thi dai gia tri se nam trong khoang tu -3 do lech chuan den 3 do lech chuan


3. RobustScaler ( tuong tu StandardScaler)
voi MinMaxScaler va StandardScaler su dung toan bo data
tuy nhien voi RobustScaler se lay data tu q1 (first quantile) den q3 (third quantile), bo data tu min -> first quantile va tu third quantile den max , vi neu co xuat hien outliers thi outliers se thuong xuat hien o min hoac max
sau khi lay data tu first quantile den third quantile , thi se tinh gia tri ki vong va do lech chuan
-> RobustScaler gan nhu k chiu anh huong cua outliers

theo ly thuyet thi MinMaxScaler < StandardScaler < RobustScaler , tuy nhien trong thuc te chung ta nen thu nhieu cach tien xu ly khac nhau de xem cach nao la cach tot nhat
=> tien xu ly de dua vao huan luyen mo hinh
=> chi co numeric feature moi scaling duoc con category feature thi khong scaling duoc

nomalization: chuan hoa du lieu = standardlization

khong tien xu ly van cho vao mo hinh duoc tuy nhien mo hinh se kho hoc hon
phai xu ly du lieu de mo hinh co the hoc de hon va voi features nao cang lien quan den target thi sau do mo hinh se chu y den features do hon
luong lon thuat toan trong machine learning deu bi anh huong boi scale, no quan tam den features nao co range lon , va it quan tam den feature co range nho



------ Voi category features
+ Type1: Tien xu ly ordinal features
thuoc tinh cua dang nay la dang phan loai tuy nhien cung co thu tu giua cac features, cach xu ly la dua ve dang so

numecal features xu ly rieng, ordinal features xu ly rieng
trong skilearn co thu vien la 'ordnalEncoder' se anh xa features de doi sang dang so

ordinal features va numeric feature la dang khac nhau nen khi chuyen doi ordinal feature chi can dua ve dang so la duoc , khong can lam tiep phan numeric features



+ Type2: Cac cach ma hoa nominal features
day la dang anh em voi ordinal features tuy nhien ordinal features lai co thu bac
nominal features thi lai khong co thu bac

cac cach tien xu ly nominal features
tien xu ly nominal co nhieu cac khac nhau va xu ly nominal features la kho nhat trong tat ca cac features

neu xu ly nominal features theo cach cua ordinal features :
xu ly ordinal features bang ordinalEncoder la ma hoa vi tri, thu tu cua chung sang dang so, ben canh do cung cho mo hinh biet duoc giua cac gia tri co ton tai quan he thu bac (Vd: tang dan, giam dan,...)
ben canh do ma hoa ordinal giup mo hinh phan biet cac gia tri khac nhau


neu ma hoa, tien xu ly  nominal features bang cach xu ly ordinal features thi vo hinh chung chung ta cho mo hinh hieu giua cac gia tri co thu bac trong khi giua cac gia tri trong nominal features khong he co thu bac

----cach 1: One-hot encoding
ma hoa 1 gia tri = 1 vector co n phan tu ( voi n la so luong gia tri khac nhau trong do n - 1 phan tu = 0 va chi co dung 1 phan tu = 1)

VD: color: red ( 1,0,0,0), green (0,1,0,0), blue (0,0,1,0), black (0,0,0,1)

Uu diem: simple, khong can dung thu vien cung lam duoc => bieu dien cac gia tri bang cac vector khac nhau
Nhuoc diem: spare data- ton tai nguyen de bieu dien  => khong hieu qua ve bo nho ,ton tai nguyen luu tru va bo nho



----cach 2: Hash encoding
no kha giong voi one-hot encoding la chi co 1 gia tri 1 con lai la gia tri 0, tuy nhien o hash encoding thi cac vector se co do dai bang nhau va do dai se do chung ta cai dat
advantage: simple and less spare
disadvantage: collision (dung ham bam ): co kha nang 2 hoac nhieu gia tri khac nhau  se bi ma hoa chung 1 vector, neu do dai vector it hon cac gia tri khac nhau thi kieu gi cung co collision  => khong che collision o nguong nao do chap nhan duoc
              no inverse-mapping( khong co anh xa nguoc )



neu muon it collision thi se ton tai nguyen con neu muon it ton tai nguyen thi se de gap collision

voi cac cach tien xu ly nhu MinMaxScaler, StandardScaler, RobustScaler, One-hot Encoding deu theo thu tu la input -> output va neu co output cung co the suy nguoc lai input nho cong thuc chuyen doi ( day goi la anh xa 2 chieu )
nhung Hash Encoding lai la anh xa 1 chieu : tu input -> output tuy nhien tu output lai khong the nao tim nguoc lai input

neu ta xay dung 1 mo hinh du doan gia nha voi ti le chinh xac coo tuy nhien khach hang lai muon truy nguoc ve xem voi vi tri nao thi gia se cao hon thi se kho, gia su ta ma hoa quan Ba Dinh la (1,0,0), quan Cau Giay (1, 0,0) , vay thi khi du doan xong chung ta lai muon biet o (1,0,0) nao gia nha se cao hon thi mo hinh se khong lam duoc neu muon lam duoc thi phai co anh xa hai chieu / anh xa nguoc ( inverse-mapping) tuy nhien voi hash Encoding lai khong co cai do

Voi One-hot Encoding va Hash Encoding muc tieu cua chung la giup mo hinh phan biet duoc giua cac gia tri voi nhau
Voi One-hot Encoding va Hash Encoding cac vector khi ma hoa cac gia tri se khong co bat ki 1 su lien quan hay thu bac gi voi nhau, khong the hien cac moi quan he gan gui giua cac gia tri

trong he quy chieu, cac vector doi 1 vuong goc voi nhau goi la he truc giao , y nghia chung cua he truc giao la doc lap hoan toan voi nhau , khong anh huong hoac tuong tac voi nhau
gia/do dai cua cac vector = 1 duoc goi la he truc chuan

=====cach 3: Word Embedding ( day la cach kho nhat va hoi co 1 chut cua deep learning mang thien huong cua NLP - neural )
Advantage: memory efficient and relationship learnt
Disadvantage: Word2vec model needed and Maybe many dimensions needed

cach nay hoi kho hieu nhung co the hieu nhu sau, gia su chung ta co 100.000 words trong 1 quyen tu dien tieng anh, va ta can phai the hien cac tu trong quyen do theo dang vector
theo deeplearning se co 3 tang chuyen doi ( input layer, hidden layer va output layer), o input layer se co 100.000 nodes o output layer cung se co 100.000 nodes tuy nhien o hidden layer lai co khoang 300 nodes,
va voi moi nodes tuong ung o input se ket noi voi 300 nodes o hidden layer , sau khi 100.000 nodes o input ket noi xong het thi moi nodes o output se ket noi voi 300 nodes o hidden layer de hien thi words,
o day se duoc chia lam 2 ma tran, ma tran 1 la input va hidden layer, ma tran 2 la hidden layer va output , o ma tran 1 se gom 100.000 hang va 300 cot con o ma tran 2 se la 300 cot va 100.000 hang , tuy nhien sau khi ket noi xong het thi nguoi ta se bo ma tran 2 di vi o day dung inverse-mapping (anh xa 2 chieu), giup chung ta biet duoc gia su ta co tu dog , tu nay nam o hang 100 thi no se hien thi vector o hang do voi do dai la 300

300 nodes o hiddenlayer se la do dai cua vector va do dai nay se do ta cai dat

vector o Word Embedding se khac voi vector o One-hot Encoding va Hash Encoding, o ONe-hot va HasH Encoding thi vector chi co 2 gia tri la 0 va 1 , con vector o Word Embedding se se gom cac gia tri khac , co the la gia tri am co the la gia tri duong , co the la so bat ki

=> o day neu 2 tu khac nhau se co vector khac nhau khong bao gio gap collision
=> Word Embedding chua chac da tiet kiem bo nho hon nhung no su dung bo nho hieu qua hon, no se luu tru nhung gia tri co y nghia thay vi luu tru nhung gia tri 0 - khong co y nghia
=> cac vector nay khong chi phan biet giua input nay voi input kia ma no con the hien muc do gan gui, tuong dong giua cac gia tri voi nhau , 2 word cang gan gui voi nhau thi goc alpha se be ( su tuong dong giua cac vector be), goc nay be thi co the hien thi la chung la tu dong nghia voi nhau hoac thuong xuyen xuat hien cung nhau trong 1 cau
=> goc alpha cang be thi hai tu cang tuong dong ve nghia, hoac xuat hien cung nhau, => alpha be la alpha gan 0 => neu alpha gan 0 thi cos alpha = 1 => neu cos alpha = 1 thi hai tu cang gan nhau ( cosine similarity)

=====> Word Embedding giup chung ta ma hoa cac gia tri khac nhau => giup ta phan biet duoc cac gia tri va the hien su gan gui giua cac gia tri khac nhau dieu ma One-hot va Hash Encoding khong lam duoc
moi quan he gan gui la tu nay gan giong nghia voi tu nao ( tu dong nghia)
----------- neural network: 1 trong nhung ung dung cua  neural network la se phong doan tu con thieu |
no se co 2 dang :1 la ma hoa cac tu xung quanh roi tim tu o giua                                     |
2 la ma hoa tu o giua roi tim tu xung quanh                                                          |
-----------------------------------------------------------------------------------------------------|

VD: Dog -> 0.27, -0.31, -0.53
    Lion -> -0.7, 0.61, 0.42
    Tiger -> -0.71, 0.6, 0.38
    Mouse -> 0.31, -0.34, 0.76

o day hidden layer ta chi cai la 3 notes nen ta se ma hoa tung tu voi do dai vector = 3

it nguoi huan luyen duoc Word Embedding -> do can rat nhieu du lieu, nguon du lieu lon moi co the huan luyen duoc, con neu data khong lon thi huan luyen khong duoc
neu nhu nhung cong ty lon nhu Google,... ho co nguon data lon thi moi co the huan luyen Word Embedding -> con voi chung ta thi se su dung nhung mo hinh co san, mo hinh da duoc huan luyen voi nhung ngon ngu khac nhau

Word Embedding con duoc goi la Word to vector

2 nguon Word Embedding:
--- nguon 1 : dai hoc Stanford  : mo hinh GloVe (Global Vectors for Word Representation ) -> mo hinh Word Embedding danh cho tieng anh
                50d, 100d, 200d la do dai cua hidden layer
                100B tokens : 100 billion words
                vector man - vector woman xap xi vector king - vecctor queen  -----> linear substructure



                mo hinh GloVe chi co tieng anh, neu dung ngon ngu khac thi se khong su dung duoc


---nguon 2: Facebook: mo hinh Fasttext -> duoc phat trien cho nhieu ngon ngu khac nhau




Step3.4 : Moi quan he giua cac variables( features, target)
cac features thuong se la cac cot input con cot labels se la target
cac cot features duoc goi la independent variables ( bien doc lap )
cot target duoc goi la dependent variables ( bien phu thuoc ) -> dua vao input de predict duoc no

thong ke co ban nhat giup chung ta danh gia ve moi quan he giua cac variables ( features va target) la correlation ( tuong quan )
Correlation: la dai luong thong ke bieu thi
    - Muc do 2 hay nhieu variables quan he tuyen tinh voi nhau, moi quan he tuyen tinh la moi quan he bac 1, trong toan hoc se la y=ax+b, x va y quan he voi nhau theo bac 1
    - He so tuong quan : [-1, 1], neu he so tuong giua hai bien ma cang gan 1 hoac cang gan -1 thi moi quan he tuyen tinh do cang manh , khi he so tuong quan giua 2 bien cang gan 1 -> he so tuong quan duong va manh, con khi he so tuong quan  giua 2 bien cang gan -1 --> he so tuyen tinh am va manh
    - Correlation does not imply causation

neu he so tuong quan = 0 -----> hai bien nay khong co moi quan he tuyen tinh voi nhau
moi quan he tuyen tinh khong am chi moi quan he nguyen nhan ket qua, khong am chi hai bien co phu thuoc hay doc lap vao nhau hay khong
moi quan he giua 2 bien co rat nhieu moi quan he co the la moi quan he bac 1 cung co the la moi quan he bac 2 hoac bac 3, bac 4,..
he so tuong quan chi the hien moi quan he tuyen tinh giua 2 bien (neu co ), neu he so tuong quan giua 2 bien gan 1 hoac -1 thi no the hien la 2 bien nay co chi so tuong quan lon/manh, neu he so tuong quan gan = 0 thi the hien moi quan he giua 2 bien co chi so tuong quan yeu
con neu he so tuong quan = 0 thi the hien 2 bien khong co moi quan he tuyen tinh bac 1 chu khong the hien 2 bien nay khong phu thuoc hay phu thuoc vao nhau


neu he so tuong quan > 0.7 hoac <-0.7 thi duoc goi la he so tuyen tinh manh
VD: GDP cua viet nam va GDP cua my duoc goi la x va y , gia su he so tuong quan cua hai bien do = 0.9 ==> khi GDP my tang thi GDP cua Viet Nam cung tang hoac khi GDP cua My giam thi GDP cua Viet Nam cung giam , tuy nhien khong phai la vi GDP cua My tang nen GDP cua Viet Nam cung tang hay vi GDP cua Viet Nam tang ma GDP my tang -> chi la no the hien khi tang thi ca 2 bien cung dong thoi tang, khi giam ca 2 bien cung dong thoi giam -> 2 bien khong he phu thuoc vao nhau
trong truong hop he so tuong quan = 0 thi khong co nghia 2 bien tren hoan toan doc lap , khong lien quan gi den nhau -> chi the hien la moi quan he giua 2 bien nay ( neu co ) thi khong phai bac 1 co the la bac 2, bac 3,...


*************************he so tuong quan la yeu to quan trong khi hoc mo hinh**********************
*************************he so tuong quan chi ap dung cho numeric features*************************



---------------cong thuc tinh toan ghi trong so ----------------------------

moi qua he tuyen tinh la moi quan he don gian ( vi day la ham bac 1) , neu trong trong bo du lieu co 1 vai features voi target co he so tuong quan lon -> su dung mo hinh tuyen tinh-> mo hinh hoc rat tot

neu trong bo data ma co 1 hoac 1 vai features va target co he so tuong quan lon thi la 1 dieu tot vi ta co the su dung mo hinh don gian nhung chay nhanh va co performance tot






step3.4.1: Moi quan he giua cac features
moi quan he giua cac features se duoc goi la (multi)collinearity
moi quan he giua 2 features thi duoc goi la collinearity (cong tuyen)
moi quan he giua nhieu features thi duoc goi la (multi)collinearity (da cong tuyen)

collinearity va multi collinearity:
    - muc do 2 hay nhieu features co quan he tuyen tinh voi nhau
    - thong thuong he so tuong quan > 0.7 hoac < -0.7  bieu thi rang 2 hay nhieu features nay co hien tuong (da) cong tuyen voi nhau


neu he so tuong quan giua cac features va target > 0.7 hoac < -0.7 => day se la dieu ma chung ta mong muon vi no rat tot
he so tuong quan giua cac features > 0.7 hoac < -0.7 la dieu chung ta khong mong muon

hau qua cua (da)cong tuyen :
- dan den redundancy ( thua thai ) khi 2 hoac nhieu features cung anh huong den target thi ta thay nhieu features laf khong can thiet
- thay doi tam quan trong cua cac features, gia su co 1 features dang rat quan trong nhung lai bi da cong tuyen voi 1 hoac nhieu features it quan trong hon khac -> giam tam quan trong cua features quan trong kia va tang tam quan trong cho features it quan trong hon

VD: y = w1*x1 + w2*x2 + w3*x3 + w4*x4 + w0
trong do :
y: nhiet do ngoai troi
x1: doanh so ban kem
x2: doanh so ban bikini
x3: doanh so ban kinh ram
x4: doanh so ban banh mi
w0: hang so


de xac dinh xem trong so x1, x2, x3, x4 , x nao anh huong lon nhat den y thi ta se can cu vao w, w nao cang lon thi x cang co nhieu anh huong den y
cach khac la chung ta se dong bang x2, x3, x4 va tang giam x1 xem sau khi thay doi x1 thi y se thay doi nhu the nao, neu thay doi x1 1 don vi ma y tang them 10 don vi -> x1 co anh huong lon den y

neu x1, x2, x3 bi da cong tuyen thi khong the nao dong bang x2, x3 ma chi tang x1 duoc , vi da cong tuyen la cung tang ,cung giam  -> khong the danh gia muc do anh huong cua x1 den y

khi cac features bi da cong tuyen thi chung ta se khong the danh gia duoc muc do quan trong cua tung features
khi biet features nao quan trong thi co the highlight no len -> chay marketing

cach loai bo da cong tuyen : giua cac he so tuong quan lon thi giu lai 1 feature va bo cac features con lai
chu y: da cong tuyen khong phai luc nao cung can loai bo, da cong tuyen co y nghia khi chung ta chu dong dung mo hinh tuyen tinh , neu chung ta xac dinh dung mo hinh tuyen tinh thi buoc loai bo da tuyen tinh la vo cung quan trong -> loai bo features du thua , tiet kiem tai nguyen
neu khong chu dinh dung mo hinh tuyen tinh ma muon su dung nhung mo hinh phuc tap hon co the hoc duoc nhung moi quan he phi tuyen giua input va output thi viec loai bo da cong tuyen la khong can thiet vi 2 features co the co moi quan he bac 1 manh voi nhau nhung moi quan he khac lai binh thuong


Step3.5: Balance data
Phan nay danh rieng cho classification, REgression se khong co
ve matrics cua classification gan nhu se khong bao gio co truong hop su dung matric accuracy vi khong the nao co su can bang data, thay vao do nguoi ta hay dung Precision , Recall va khi khong con cach nao khac thi dung F1-score

thuong ta se lam viec voi bo du lieu co 2 class (binary classification ) , va 1 trong so 2 class do se co nhieu sample hon class con lai
-> thuong class chung ta quan tam hon la class thieu so
khi huan luyen mo hinh ma ti le class thieu so it  qua  -> mo hinh tap trung vao class da so

-> de mo hinh co the quann tam den class quan trong thi chung ta can can bang du lieu (balance data)

-> thuc te khong nhat thiet can can bang data ma chi can lam cho ti le chenh lech giua class da so va class thieu so it di la duoc

balance data khong nhat thiet can bang data ve mat so lieu chi can giam ti le chenh lech la duoc


de balance data co rat nhieu cach: chung ta co the oversampling ( tao them sample cho class thieu so )  -> tao co hoi cho mo hinh tiep xuc voi class thieu so nhieu hon
cach don gian nhat cua oversampling la tao ra cac ban copy cua nhung sample thuoc class thieu so
cach nay don gian nhung co nhuoc diem la mo hinh chi tiep xuc voi mo hinh thieu so thuong xuyen hon nhung ma khong da dang hon , la van 1 de bai va gap nhieu lan  -> hieu qua bi han che
-> cach nay rat don gian tham chi khong can dung thu vien cung co the lam duoc, chi can dung thu vien random cua python la xong


cach cao cap hon cua oversampling
thay vi tao ra nhung sample giong y chang sample cu  -> tao ra nhung du lieu tong hop -> tao ra nhung sample moi van mang dac diem cua sample cu nhung khong giong y chang

thuat toan SMOTE ( synthetic minority over-sampling technique): hieu co ban la se tao ra cac sample moi nhung mang dac diem cua sample cu nhung khong giong y chang, vi du giua 2 sample ta se lay trung diem cua 2 sample do -> do la sample moi
thuat toan ADASYN


nguoc lai voi oversampling la under-sampling: la bo bot sample o class da so di
thuong voi data scientist se ua chuong oversampling hon la under-sampling , vi under-sampling phai bo bot data ma voi data scientist du lieu la vo cung quy gia , ta thuong co xu huong muon cang nhieu du lieu hon cang tot -> tuy nhien khong phai nhieu data la mo hinh se tot-> tuy nhien chung ta van theo xu huong muon co nhieu data

vay nen nguoi ta se hay dung over-sampling hon under-sampling hoac nguoi ta co the su dung ket hop ca over-sampling va under-sampling : over-sampling cho class thieu so va under-sampling se cho class da so

-> ti le giua class thieu so va class da so < 10 -> imbalance dataset : du lieu mat can bang
-> ti le giua class thieu so va class da so > 10 -> highly imbalance dataset: du lieu rat mat can bang


-------Truc quan hoa du lieu - Data visualization -----------

truc quan hoa du lieu se giup cho nhung nguoi trong nganh lan nhung nguoi ngoai nganh co the hieu ve data va mo hinh hoac ket qua ma minh dua ra
trong python se co rat nhieu thu vien lien quan den truc quan hoa du lieu: matplotlib, seaborn, ....
trong do 2 thu vien pho bien nhat la matplotlib va seaborn ( trong do matplotlib duoc coi la thu vien quoc dan )
muon run duoc seaborn phai cai duoc matplotlib


cac loai bieu do duoc chia ra lam 2 loai chinh :
    1. bieu do don bien: la bieu do ma moi bieu do con chi the hien cho 1 bien
    2. bieu do da bien: la bieu do the hien 2 hoac nhieu bien hon


        1.1 bieu do don bien Histogram (chi ap dung cho numeric features) :
            la bieu do phan data thanh cac nhom ->tao goc nhin co ban ve phan bo cua du lieu
        1.2 bieu do don bien Density Plot :
            bieu do nay kha giong bieu do Histogram tuy nhien voi histogram chung ta can roi rac hoa data , con voi density plot thi lien tuc hoa data
        1.3 bieu do don bien BoxPlot: trong boxplot thi diem duoi cung se la min, diem tren cung la max, duong mau xanh la cay la median , duong mau xanh nuoc bien ben duoi va song song voi duong xanh la cay la first quantile , duong mau xanh la cay la second quantile, duong xanh nuoc bien ben tren song song voi duong xanh la cay la third quantile
            -> truc oy la bien ( dai gia tri)



        Correlation matrix plot: la 1 ma tran vuong voi so hang  = so cot  = so luong variables
        ma tran doi xung se co cac phan tu o  duong cheo chinh se = 1 -> vi 1 bien bao gio cung co he so tuong quan = 1 doi voi chinh no -> cac phan tu khong o duong cheo chinh thi se co tinh chat doi xung
        neu lam nhu tren thi se rat kho hieu doi voi moi nguoi

        2.1 Bieu do da bien Ket hop Matplotlib va Seaborn - bieu do HeatMap (bieu do nhiet)
        dung bieu do HeatMap de ve Correlation Matrix
            -> day la bieu do da bien dau tien, bieu do da bien cho biet moi quan he giua 2 bien khac nhau

        2.2 Bieu do Scatter Matrix Plot: bieu do nay cho chung ta biet ve phan bo data khi ta chi quan tam den 2 bien , duong cheo chinh se la so do histogram vi khong the nao truc quan hoa 1 bien voi chinh no duoc, cac phan con lai se la bieu do phan bo cua data khi ta chi quan tam den 2 bien


        Data visualization with matplotlib
        trong matplotlib quy uoc moi 1 bieu do chung ta ve se can dinh nghia 1 figure
        figure se la khung ben ngoai se chua toan bo moi thu chung ta muon ve ben trong
        ben trong figure se co 1 hoac nhieu axes ( khung con ) , moi thu chung ta ve la ve trong axes
        ben trong axes se ve do thi, do thi se co 2 loai: do thi trong khong gian 2 chieu va do thi trong khong gian 3 chieu     -> thuong chung ta se ve trong khong gian 2 chieu , it khi ve trong khong gian 3 chieu
        trong do thi khong gian 2 chieu ta se co he truc toa do decade (he truc xOy), truc se goi la axis , 1 truc la axis , nhieu truc la axes tuy nhien trong matplotlib thi 2 thu nay khong lien quan den nhau, axes la khung nho va axis la truc
        trong moi truc se co 2 thu: label ( ten cua truc ) va stick ( thang chia cua truc )
        duong ve la line 2d ( duong ve trong khong gian 2 chieu )
        title la ten cua bieu do do
        trong do thi co the co nhieu duong ve
        khi ta ve nhieu duong trong 1 do thi can phai luu y :
            su dung grid (luoi) - giup de dang the hien gia tri o truc tung, truc hoanh de hon
            legend (chu thich) - chi cho nguoi xem duong nay la cai gi duong kia la cai gi -> chung ta khong can xem bang chu thich nen de dau ma matplotlib se tu dong de bang chu thich o noi phu hop





----------Supervised learning algorithms (cac thuat toan trong supervised learning)
1. Regression ( hoi quy)
1.1 linear Regression ( hoi quy tuyen tinh )
tuyen tinh la bac 1

co 2 tu rat de nham lan trong tai lieu hoc thuat (tieng viet): chinh la linear regression : hoi quy tuyen tinh va recurrent neural network : mang no-ron hoi quy
trong dich thuat tu regression va tu recurrent lai cung mang y nghia la hoi quy tuy nhien 2 tu nay lai mang ham y khac nhau

tu regression trong linear regression : tu output tim nguoc ve input de co the tim duoc moi quan he giua input va output
tu recurrent trong recurrent neural network: lap di lap lai


Linear regression :
    - 1 trong so cac thuat toan co ban va don gian nhat trong Supervised learning
    - Simple linear regression: 1 input feature
    - Multiple linear regression : 2 input features tro len
    - phu hop voi cac linear dataset

    (cong thuc tinh se duoc ghi trong so )
    VD: chung ta muon xay 1 mo hinh du doan muc luong cua 1 nhan vien dua vao so nam kinh nghiem lam viec
    input: so nam lam viec
    output: muc luong du doan
    mo hinh don gian nhat la mo phong moi quan he giua input va output thong qua 1 ham tuyen tinh : y = ax+b -> muon tim ra a va b de tu do lay a nhan voi x (so nam lam viec ) + b = y (muc luong du doan)
    sau khi truc quan hoa toan bo nhan vien len khong gian 2 chieu , duong thang toi uu la duong thang co khoang cach trung binh, tong khoang cach tu cac diem du lieu den duong thang do ngan nhat thi do duoc goi la duong thang toi uu ---- duong thang do la duong thang y =ax+b
    ->mo hinh khong the nao du doan dung het tat ca moi nguoi duoc, chi du doan dung duoc 1 phan nao do, moi du doan se co 1 chut sai lech -> duong thang toi uu la duong thang toi thieu hoa trung binh sai lech tu tat ca cac diem du lieu cho den duong thang du doan

    lam sao tim duoc duong thang toi uu :
        luc dau duong thang nay se nam xa so voi cac diem du lieu tuy nhien trong qua trinh huan luyen dua vao trung binh sai so hoac tong sai so giua gia tri du doan va gia tri thuc te thi he so a va hang tu tu do b se tu dong update -> cang ngay cang fit qua cac diem du lieu nay ( se lien quan den phep nhan ma tran va ma tran nghich dao )
        khoang cach cua moi diem du lieu den voi duong toi uu se la duong thang vuong goc voi truc hoanh



    Multiple linear regression :2 hoac nhieu input -> output
    epsilon la thanh phan nhieu/ thanh phan loi , vi co thanh phan epsilon nen cac diem du lieu se khong nam tren duong thang ma bi lech di
    Vd cua epsilon : 2 nhan vien trong cong ty co cung so nam lam viec 4 nam nhung muc luong 2 nguoi lai khac nhau, cung input nhung output co the khac nhau -> epsilon cho biet rang du doan cua mo hinh se co sai lech , sai lech co the do nhieu yeu to -> do data no nhu the hoac do mot vai yeu to trong thuc te  ma khong the cho vao mo hinh duoc, se co nhung yeu to anh huong den du doan output cua mo hinh ma chung ta khong the cho vao trong mo hinh duoc -> khien cho du doan cua mo hinh se lech so voi thuc te
    chung ta khong the tim duoc 1 duong thang di qua tat ca nhung diem data 1 cach hoan hao , nhung muc tieu cua chung ta tim duoc duong di qua nhung diem data cang gan cang tot, cang toi hieu hoa sai so giua gia tri thuc te va gia tri du doan thi cang tot

    mo hinh linear regression co dac diem :
        no la 1 mo hinh don gian, no phu hop voi bo du lieu nao co tinh chat tuyen tinh (bo du lieu tuyen tinh: la bo data co 1 hoac 1 vai cac feature co he so tuong quan lon voi target)  -> mo hinh linear regression se cho performance tot va do chinh xac cao
        neu bo data khong co tinh chat tuyen tinh -> mo hinh linear regression se co performance kem
        x : features - independence
        y : target - dependence


    Uu diem va nhuoc diem cua linear regression:
        Uu diem:
            - Simple to implement and efficient to train - de trien khai va hieu qua khi huan luyen
            - Overfitting can be reduced by regularization - co the giam hien tuong overfiting bang regularization ( overfitting la hien tuong khi mo hinh hoc qua ki ve data huan luyen -> thuoc long ca nhung chi tiet nho va nhieu, dieu do khien no hoat dong rat tot voi nhung du lieu hien tai va hoat dong rat kem voi du lieu moi )
            - Performs well when the dataset is linearly separable - hoat dong tot khi tap du lieu phan tach tuyen tinh

        Nhuoc diem:
            - Assumes that the data is independent which is rare in real life - gia dinh du lieu doc lap, dieu nay hiem khi xay ra trong thuc te
            - Prone to noise and overfitting - de bi nhieu va overfitting
            - Sensitive to outliers - nhay cam voi cac gia tri ngoai lai -> neu  sai so cua outlier lon va lai con la L2 value thi sai so cang lon hon nua va dieu do se khien mo hinh can tap trung vao nhieu hon cho outliers de toi thieu hoa -> can loai bo outliers trong buoc tien xu ly du lieu

-> neu can su dung data outliers thi can co phuong phap giam thieu su khac biet giua outliers va cac data khac hoac su dung cac mo hinh khac co performence tot hon khi dung outliers






1.2 Polynomial Regression ( hoi quy da thuc )
    doi khi ham bac 1 qua don gian de the hien duoc moi quan he giua input va output, chung ta kho co the ve duoc linear regression nao co the di qua het tat ca cac diem data duong -> chung ta se can mo hinh phuc tap hon -> polynomial regression ( hoi quy da thuc ) se gom ham bac 2 bac 3 bac 4,....
    -> mo hinh nay duoc su dung khi bo du lieu khong co moi quan he tuong quan lon giua features voi target -> mo hinh nay it khi su dung do trong truong hop khong co features nao co he so tuong quan lon voi target thi nguoi ta co rat nhieu mo hinh khac tot hon, phu hop hon so voi polynomial regression





cac cau hoi khi di phong van nhieu noi se hoi :
    - phan biet supervised va unsupervised
    - phan biet L1 value va L2 value
    - phan biet precision va recall
    - phan biet linear regression va logistic regression




2. Classification (phan loai)
2.1 Logistic Regression: day la thuat toan de bi nham lan voi thuat toan linear regression
    la thuat toan dac biet , trong ten cua thuat toan co chua regression nhung no lai la thuat toan cua classification, logistic regression duoc xay dung dua tren linear regression
    trong thuat toan logistic regression: input van di qua 1 mo hinh tuyen tinh nhu linear regression (input = x , output : 1 gia ngau nhien nao do ) -> bien output thanh bai toan classification bang cach cho output di qua ham sigmoid
    tac dung cua ham sigmoid : bat ke input la so nao-> output se la so nam trong khoang (0,1)
    vay thi sau khi co output cua linear regression -> nguoi ta se lay output do va cho di qua  ham sigmoid -> sau khi dua output qua ham sigmoid thi nguoi ta se duoc 1 so nam trong khoang tu 0 den 1 -> ta can dat 1 gia tri nguong, thuong thuong nguoi ta dat gia tri nguong = 0.5 -> neu output cua ham sigmoid > 0.5 thi data nay thuoc ve class 1
    neu output sau khi qua ham sigmoid < 0.5 thi thuoc class so 0
    VD : neu output cua ham sigmoid > 0.5 -> benh nhan bi Covid
         neu output cua sigmoid < 0.5 -> benh nhan co suc khoe binh thuong

    sau nay khi dung mo hinh Logistic regression, neu ta muon tap trung mo hinh vao precision hay recall cua class positive thi chi  can thay doi nguong la duoc  ( neu muon phat trien mo hinh theo recall thi chi can giam nguong di la duoc, con muon theo precision thi tang nguong len)
    -> cach bien doi bai toan linear regression sao cho phu hop voi bai toan classification ( linear regression + sigmoid = logistic regression)
    ly do moi nguoi ngay truoc thich dung ham sigmoid: ham sigmoid se dap bep input (input la 1 so nam trong khoang tu am vo cung den duong vo cung ) nhung output cua ham sigmoid chi la 1 so nam trong khoang tu 0 den 1 -> output nay se giong xac xuat -> ham sigmoid nay vua co the dua ra du doan vua co the dua ra duoc la chac chan bao nhieu % su viec co the xay ra VD neu output cua sigmoid = 0.8 thi chung ta co the noi voi mn la mo hinh cua chung ta ket qua co the dat duoc len toi 80%

    Linear regression thi chi co the dua ra du doan la gia su ong AI nay co muc luong la 20tr/thang va khong chac chan bao nhieu % la se ra duoc ket qua do
    Logistic regression co the dua ra duoc la ong AI nay co muc luong 20tr/thang va ti le la bao nhieu % se ra duoc ket qua do

    ham logistic regression la mot ham kha dac biet khi nua regression cua no mang dac trung tuyen tinh ( vi goc cua no la linear regression ) con nua con lai cua no la phi tuyen ( ham sigmoid la mot trong so nhung ham phi tuyen )
    moi uu diem, nhuoc diem cua linear regression thi cung duoc ap dung y chang cho logistic regression

    Uu diem va nhuoc diem cua Logistic REgression:
    Uu diem : phu hop voi bo du lieu co tinh chat tuyen tinh ( vi 1 nua cua no la linear regression )
        - Less prone to overfitting but it can overfit in high dimensional datasets - it bi overfitting nhung no co the overfit trong cac tap du lieu co chieu cao
        - Efficient when the dataset has features that are linearly separable - hieu qua khi tap du lieu co cac dac trung phan tach tuyen tinh
        - Easy to implement and efficient to train - de trien khai va hieu qua khi huan luyen

    Nhuoc diem:
        - Should not be used when the number of observations are lesser than the number of features - khong nen su dung khi so quan sat nho hon so dac trung
        - Assumption of linearity which is rare in practise - gia dinh tuyen tinh, dieu nay hiem khi xay ra trong thuc te
        - Can only be used to predict discrete functions - chi co the su dung de du doan cac ham roi rac
        - de bi anh huong boi outliers

2.2 Support vector machine ( vua su dung duoc cho bai toan regression va classification )
    1 trong nhung thuat toan kho nhat va cung la 1 trong nhung thuat toan thu vi nhat trong machine learning
    o cac thuat toan khac thi khong bang cach nay thi bang cach kia moi nguoi cung se biet ve no
    y tuong cua support vector machine la : vi du chung ta muon xay dung 1 mo hinh giup phan biet ngua va lua, voi training test la 2000 data trong do bao gom 1000 data la ngua 1000 data la lua , neu chung ta cho toan bo vao training thi se rat mat thoi gian
    -> chung ta co the lam giam thoi gian bang cach training mo hinh voi nhung buc anh de bi nham lan giua ngua va lua, neu mo hinh phan biet duoc chung thi kha nang cao mo hinh se phan biet duoc nhung buc anh con lai

    de co the phan tach diem du lieu ve hai phia cua duong thang do, trong thuc te chung ta se co vo so cac duong thang co the phan tach du lieu nhu vay va nhung duong thang do duoc goi la hyperplane
    hyperplane : sieu phang (trong khong gian 2 chieu sieu phang se duoc hien thi la 1 duong thang )
    dac diem cua hyperplane la : cac sieu phang se phan tach 1 cach hoan hao bo training data ve 2 phia cua sieu phang
    -> vay thi can chon hyperplane nao trong tuong lai de neu ta data moi thi kha nang data nay se duoc phan chia cao nhat co the - can tim hyperplane nao co the maximum, toi da hoa duoc van de trong tuong lai neu co nhung diem data moi thi nhung diem data nay se duoc phan chia 1 cach hoan hao
    ta can chon hyperplane thoa man 2 dieu kien :
        - cach deu 2 class , hyperplane can cach deu 2 diem nhung diem gan nhat thuoc ve 2 class
        - hyperplane can toi da hoa khoang cach


    optimal hyperlane : sieu phang toi uu vi no thoa man 2 dieu kien do la cach deu nhung diem gan nhat thuoc ve 2 class, so diem gan nhat thuoc ve 2 class co the > 1  va dieu kien thu 2 la maximum khoang cach, qua nhung diem gan nhat voi hyperplane chung ta se ke nhung duong thang song song voi duong thang hyper -> ta goi do la margin (bien)
    -> trong vo so hyperplane chi co duy nhat 1 hyperplane co the dat duoc ca 2 dieu kien do -> do la optimal hyperplane -> hyperplane maximum trong tuong lai neu ta co nhung diem data moi , diem moi nay se roi vao class cua tung cum,
    gio chung ta can tim duong phang nao cach deu va cach xa nhat cac diem thuoc ve 2 class -> de trong tuong lai no se tang kha nang predict dung
    cong thuc cua optimal hyperplane la duong thang y = ax+b , tuy nhien cong thuc nay chi phu thuoc vao nhung diem gan nhat thuoc ve 2 class
    support vector la nhung diem truc tiep anh huong den cong thuc cua hyperplane
    co the noi den nhu vi du ve lua va ngua, thi chung ta se chon a 6 tam anh ngua trong giong lua nhat trong so 1000 tam anh cua con ngua va 4 tam anh con lua giong con ngua nhat trong so 1000 tam anh cua con lua va cho mo hinh hoc, voi y tuong la neu mo hinh co the hoc 10 tam anh tren va phan biet duoc nhung sample kho tren thi nhung easy sample khac mo hinh hoan toan co the phan loai duoc
    support vector machine co 2 diem thu vi:
        - ve mat cong thuc, no chi dua vao sample de bi nham nhat nam tu cac class, cac diem de phan loai thi khong anh huong gi
        -

    -> trong tuong lai van se co kha nang optimal hyperplane du doan sai tuy nhien kha nang du doan dung cua no se la cao hon so voi cac hyperplane khac
    -> support vector machine co the trien khai cho mo hinh nhieu class chu khong phai chi co moi 2 class (binary class)


   trong thuc te khong phai luc nao data cung de trien khai, cung se tu phan loai vao cac nhom rieng biet ma chung se tron lan vao voi nhau ( du ta co co gang nhu nao di nua thi chung ta cung khong the ke 1 duong thang nao de phan chia cac data nam ve 2 phia cua duong thang )
   Trong khong gian 2 chieu, data khong the phan chia 1 cach tuyen tinh duoc - co nghia la ta khong the ke 1 duong thang de chia data nam ve 2 phia cua duong thang duoc
   -> chung ta can dua data do len khong gian nhieu chieu hon VD nhu dua len khong gian 3 chieu

   trong khong gian 3 chieu ( 3D space) ta phai tao them 1 chieu moi , chieu moi se co cong thuc la to hop nao do cua nhung chieu cu VD : chieu moi la z, cong thuc cua z co the la z = 5*X1 * 6*X2 (X1, X2 la chieu cu)
   chieu moi nay co the them vao nhu the nao ?, cong thuc nhu nao de trong chieu khong gian moi , data co the duoc phan chia 1 cach tuyen tinh
   -> so chieu cua hyperplane se kem hon so chieu cua khong gian la 1 : VD trong khong gian 2 chieu ( 2D space) so chieu cua hyperplane la 1, trong khong gian 3 chieu thi so chieu cua hyperplane la 2

   -> viec tao them mat phang trong machine learning duoc goi la kernel trick, kernel trick la map nhung feature input o khong gian it chieu len khong gian nhieu chieu hon
   trong thuc te khi su dung support vector machine , nguoi ta se khong hi vong la hyperplane se chia data 1 cach perfect ,nguoi ta can chap nhan no se co sai so , nen trong thuc te se co 1 sai so la penalty , VD neu penalty = 5 co nghia la trong phia class nay se co toi da 5 phan tu thuoc class kia, va trong phia class kia se co toi da 5 phan tu cua class nay -> nguoi ta chap nhan viec chia se khong duoc hoan hao
   -> support vector machine ve mat ki thuat thi no khong su dung het toan bo du lieu, ma chi su dung cac diem du lieu nao de gay nham lan nhat , thu hai la no co kha nang tang them chieu , nhung chieu nay se la cac ham phi tuyen cu nhung input ban dau , no khong the nao la z = ax+by vi neu x va y khong phan chia duoc tuyen tinh ma z la tuyen tinh cua x va y thi no cung khong the phan chia tuyen tinh duoc -> thuong ham z se la ham phi tuyen : nhu ham da thuc, ham mu ,..

   ---> support vector machine se duoc dung trong ca bai toan classification va regression

    neu trong bai toan co 3 class khac nhau thi chung ta se co 2 cach:
    cach 1: giua 2 class ta se ve 1 optimal hyperplane sau do noi chung lai voi nhau ( trong so co ghi chi tiet hon)
    cach 2: tao ra 3 mo hinh rieng , moi mo hinh se chua 2 class

    -> dung support vector machine gan nhu chac chan se them chieu moi, ma chieu moi se la ham phi tuyen
    -> mo hinh nay se hoat dong rat tot voi cac du lieu co su phuc tap giua input va target va khong co feature nao co moi tuong quan lon voi target
    ->support vector machine la  mo hinh phi tuyen


2.3 K-nearest neighbors ( vua su dung duoc cho bai toan regression va classification )
    la thuat toan kha co ban va don gian, bai toan nay ap dung cho ca classification va regression , gia su chung ta xay dung 1 mo hinh de phan loai data thuoc class A hay class B ( tat nhien chung ta co bo data co danh nhan )
    khi co data moi va ta muon xac dinh xem no thuoc class nao thi chung ta can:
        - can xac dinh so k, so k se la so khi ta co diem data moi ta se tim trong bo du lieu k diem nao gan voi diem data moi nay nhat

        co the giai thich la khi dat he so k = bao nhieu do,vi du k = 3, chung ta se xem trong bo data , tim xem 3 gia tri nao gan nhat voi diem du lieu moi, neu da so diem thuoc class A thi diem data moi do se thuoc class A
        tim khoang cach gia tri nao trong bo du lieu gan voi diem du lieu moi nhat  = euclid

        so k thuong khong co quy tac chon tuy nhien trong cong viec, moi nguoi thuong hay chon k la so le, va khong chon k be qua hoac lon qua do neu chon k be qua hoac lon qua thi class da so se co loi , khi cho k o giua , no se khien su chenh lech giua class da so va class thieu so it hon
        so k hay chon so le vi mo hinh K -nearest-neighbour thuong dung cho bai toan binary classification ( binary : 2 class ), neu ta dat k la so le thi se tranh duoc truong hop ra ket qua hoa (2 diem gan nhat thuoc class A, va 2 diem gan nhat thuoc class B)
        neu vao truong hop co 3 class, k = 5 output chung ta co class A co 2 diem gan new data point, class B co 2 diem gan new data point, class C co 1 diem gan new data point -> de giai quyet chung ta se co 2 cach
            cach 1: tang k -> xem class nao co nhieu diem gan new data point thi phan loai new data point theo class do
            cach 2: tinh khoang cach trung binh xem cac diem cua class nao gan voi new data point hon thi phan loai new data theo class do

-> cac mo hinh khac deu co qua trinh huan luyen , con mo hinh K -NN se khong co qua trinh huan luyen ma chuyen qua qua trinh trien khai
-> khong co qua trinh huan luyen se co nhuoc diem gi
* luu y:
    khi dem mo hinh linear regression di trien khai thi cac he so ta can mang di de trien khai la he so beta hoac w, -> sau khi huan luyen mo hinh xong thi nhung data se het tac dung , vi o trong qua trinh huan luyen , data se giup cho ta tim duoc he so beta 0, beta1, beta 2,.. -> sau khi huan luyen xong data co the khong can den thu chung ta can la cac gia tri beta
    tuong tu voi cac mo hinh khac cung nhu the, data sau khi huan luyen xong co the khong can den
    tuy nhien voi K- NN , tai vi mo hinh nay khong co qua trinh huan luyen nen toan bo data can phai giu lai

    voi cac mo hinh khac, ganh nang ve thoi gian, van de ve xu ly se nam trong qua trinh training ( gia su chung ta co 100 diem data point thi huan luyen se nhanh, neu co 1.000.000.000 diem data point thi huan luyen se lau hon nhung tat ca nhung dieu do se nam trong qua trinh huan luyen , con khi dem mo hinh di trien khai thuc te thi thoi gian trong khi trien khai la nhu nhau )
    tuy nhien voi mo hinh K- NN lai khong nhu vay , o mo hinh nay qua trinh huan luyen = 0, thoi gian trien khai se tang dan theo kich thuoc cua  bo du lieu
    => mo hinh K- NN chi duoc su dung khi co it sample , neu co nhieu sample thi thoi gian trien khai , tinh toan se rat lau

    -> mo hinh nay kho co the mo rong
    -> thuat toan K- NN nay duoc goi la non-parametric-algorithm (thuat toan khong co tham so, so k la sieu tham so)
    -> thuat toan linear regression, logistic regression, polynomial regression, support vector machine la nhung thuat toan co tham so hay con goi la parametric-algorthm





2.4 Naive Bayes

2.5 Decision tree  ( vua su dung duoc cho bai toan regression va classification )
    trong thuc te , cay coi thi goc se o duoi cung va len cao dan la than va la, tuy nhien trong lap trinh, thi goc cua decision tree lai nam o tren cung va di dan xuong la than va la
    giup chung ta dua vao 1 vai dieu kien, so sanh de giup chung ta co nen dua ra quyet dinh nhu the hay khong
    decision tree se gom 2 phan : decision nodes (day la noi dua ra nhung so sanh ) va leaf nodes ( noi dua ra quyet dinh) -> ben canh 2 phan nay se co 1 thanh phan dac biet la root node : day la node xuat phat, la goc cua cai cay , node nay se khong co node cha, con nhung phan khac se co node cha
    uu diem cua decision tree:
        - mo hinh nay cuc ki de giai thich, khi chung ta dua ra duoc du doan roi neu nguoi khac hoi vi sao lai dua ra du doan nhu vay thi chung ta rat de giai thich chi can dua ra cach giai quyet van de tu duoi goc len la duoc

    nhuoc diem:
        - do chinh xac thap , do chinh xac cua decision tree khi dung 1 minh khong cao va rat de bi overfitting ( neu chung ta de cho decision tree phat trien cang cao, phan tich duoc nhieu tinh huong voi do chinh xac cao trong qua trinh training thi trong qua trinh trien khai thuc te thi do chinh xac rat thap do mo hinh bi phuc tap qua

    bay gio se co 1 dieu chung ta can phai luu y, o tung decision nodes ta nen chon features nao de danh gia , vi sao o node goc (root node) lai chon tham so nay ma khong chon tham so khac , cach so sanh de lua chon node nao la root node , feature duoc coi la node goc khi co su chenh lech trong lua chon ( su chenh lech cang nhieu cang tot )
    khi chung ta chon feature de lam node , chung ta chon lam sao maximised su lech giua 2 class, cang lech cang tot
    neu phan chia chua du tot thi chung ta lai phan chia tiep de lech han ve 1 class, chung ta se chon feature node sau do se phan chia den khi nao co dieu kien de chung ta ket thuc viec phan chia : do sau toi da cua chung ta den roi (VD: chung ta dinh nghia do sau cua cay la 5 level, thi khi den level thu 5 thi chung ta se dung viec phan chia) , neu ma so luong sample o leaf decision no duoi 1 nguong nao do , VD o phan phan chia tiep theo ma con it nguoi qua thi chung ta co the dua ra du doan luon hoac do lech giua cac sample qua lon thi co the dua ra quyet dinh

    cach danh gia su chenh lech giua cac class trong node:
        chi so Gini: trong dataset neu do lech giua cac class cang nhieu dieu do cang tang kha nang tinh thuyet phuc hon
        chi so Gini hay con duoc goi la Gini index hay Gini Impurity (impurity: tap)

        => chi so Gini danh gia do pha tap cua nodes -> chi so cang be cang tot , chi so Gini Impurity max = 0.5 khi so luong sample cac class bang nhau , chi so Gini cang be cang tot, chi so Gini be nhat = 0 (tot nhat), chi so Gini max = 0.5 (toi nhat)

        -> chi so Gini cang be -> do lech giua cac class cang lon , cac nhanh cang lech chi so cang khoe
        -> sau khi so sanh chi so Gini cua cac features, chi so Gini cua feature nao be nhat thi se duoc chon lam root node
-> trong machine learning , decision tree duoc danh gia la mo hinh yeu (mo hinh nay de giai thich nhung performance khong cao , di kem voi do la mo hinh nay khong co su on dinh )
-> doi voi cac mo hinh khac, neu co them diem data moi - neu khong phai outliers thi gan nhu mo hinh khong thay doi gi , co voi decision tree neu co them diem data moi thi co kha nang cao se thay doi cau truc mo hinh

-> neu decision tree bi thay doi root node thi se bi thay doi toan bo ca cai cay do
-> mo hinh on dinh la mo hinh gan nhu khong thay doi gi neu co them data




###################### Ensemble method #################
Ensemble method la (mot cach thuong noi la lay so luong bu cho chat luong) thuat toan dung so luong bu cho chat luong - tuc la ta se ket hop nhieu model yeu de duoc 1 model khoe va chinh xac hon va on dinh hon
Ensemble method se co 3 nhanh chinh:
    - nhanh 1 : Bagging
    - nhanh 2 : Boosting
    - nhanh 3 : Stacking


---- Nhanh 1: Bagging va Boosting se dung nhieu mo hinh nho va yeu sau do ket hop lai de dua ra du doan co do chinh xac cao hon , tuy nhien cach su dung cac mo hinh nho nay se khac nhau
VD voi Begging , cac mo hinh nho se duoc su dung dong thoi va song song voi nhau , cu the hon la cung su dung cac mo hinh va dua ra ket qua, sau do se tong hop tat ca cac ket qua ma cac mo hinh du doan ra -> do goi la Begging
Begging thi cac mo hinh se chay dong thoi voi nhau con Boosting thi cac mo hinh se chay noi tiep nhau , tung mo hinh con se chay lan luot voi nhau , mo hinh con dau tien se chay voi toan bo du lieu sau do se dua ra du doan (ket qua du doan cua mo hinh con dau tien co the dung hoac co the sai) , mo hinh con tiep theo se tap trung nhieu hon vao du lieu sai cua du doan cua mo hinh truoc , tiep theo do cac mo hinh sau se tap trung hon vao cac data sai cua mo hinh dung truoc no

        1. Begging: 1 Thuat toan noi tieng trong Begging la Random forest
            Random forest  ( vua su dung duoc cho bai toan regression va classification ): thay vi chung ta chi dung 1 decision tree de dua ra ket qua (va xac suat ket qua dung cung rat thap) thi chung ta se ket hop du doan cua nhieu decision tree lai voi nhau --> ket qua duoc da so mo hinh du doan ra se duoc chon lam ket qua chinh xac, VD : chung ta muon dau ra la cho 1 nguoi vay tien hay khong , voi Begging la 100 decision tree, trong do 60 decision tree co ket qua cho vay, 40 decision tree co ket qua khong cho vay
            ket qua dau ra chinh xac tu 100 decision tree do la co cho vay ( do 60 decision tree co ket qua cho vay va do la ket qua da so )

            strong classifier duoc dua tren ket hop nhieu weak classifier
            cach huan luyen random forest (mo hinh huan luyen ghi trong so):
            step1: dau tien chung ta can xac dinh chung ta se can su dung bao nhieu decision tree ( gia su chung ta su dung 100 decision tree)
            chung ta se khong the nao dung training dataset goc de training cho 100 decision tree duoc , ma chung ta can tao cac training dataset con tu bo training dataset goc , cac training dataset con thuong la 70% sample cua bo training dataset goc, lay mau 70% cho training data 1, 70% cho training data 2,......, 70% cho training data n
            sau do se dung nhung bo du lieu con da chia o ben tren de huan luyen cho cac decision tree
            sau khi tat ca cac decision tree dua ra ket qua, chung ta se tong hop lai toan bo ket qua do
            Voi bai toan classification: ket qua nao chiem da so thi do se la ket qua du doan dau ra
            Voi bai toan regression: thi chung ta se lay ket qua trung binh

            tai sao phai chia ra lam cac training dataset con trong khi khong su dung toan bo training dataset goc de training cho toan bo decision tree ?
            Tai vi, neu chung ta huan luyen  cac decision tree voi cung training dataset goc thi ket qua output se y het nhau, va tu do se kho co su chon loc , khong co su da dang trong output


kieu du lieu ma pandas doc va in ra man hinh la Dataframe
thu vien chua tat ca ham info, describe,..... -> thu vien se tao ra 1 ban report chua tat ca cac thong tin ma minh can biet ve du lieu la thu vien "ydata_profiling"
thu vien scikit-learn la mot thu vien chuyen dung cho mo hinh ( dac biet o machine learning)

data leakage: do data tu train data sang test data
neu khong co random_state thi khong the nao so sanh lan train nao se tot hon vi moi lan train se la 1 bo du lieu khac nhau
random_state phai la 1 so co dinh

trong StandardScaler se co 3 phuong thuc di kem: fit, transform, fit_transform
fit():  moi cot feature se kiem tra xem do lech chuan, kky vong la bao nhieu
transform(): muon transform duoc thi can fit() truoc
fit_transform(): phuong thuc nay se gop ca 2 phuong thuc tren


khi tien xu ly du lieu bo train thi co su dung fit -> roi sang transform con voi bo test thi khong co fit chi co transform
-> chi co the transform thi co it nhat 1 lan fit , neu chua fit ma transform luon thi se loi
khong duoc bien transform toan bo data vi no se bi data leakage




cac thu vien trong machine learning
1. Numpy: la thu vien xu ly cac ma tran, number thi se su dung numpy -> no cho phep lam viec hieu qua hon voi cac mang va ma tran, trong computer vision se su dung nhieu numpy vi cac anh la tap hop cua , la cac array, cac mang
numpy ho tro tot cho user trong viec thuc hien cac phep toan dai so
numpy co toc do xu ly nhanh hon gap nhieu lan python thuan
numpy giup don gian hoa cac phep tinh toan dai so


2. pandas: la thu vien chuyen xu ly cac van ban
pandas co the xu ly tap du lieu khac nhau ve dinh dang: chuoi thoi gian, ma tran du lieu, bang khong dong nhat
pandas co kha nang doc import du lieu tu nhieu nguon khac nhau : csv, ....
pandas tich hop tot voi cac thu vien khac cua python
pandas giup xu ly du lieu nhanh va hieu qua hon


2. sklearn :
sklearn la thu vien chuyen lam viec voi cac thuat toan trong machine learning
sklearn cung cap 1 tap cac cong cu xu ly cac bai toan machine learning va statistical modeling
sklearn co the tuong tac voi cac thu vien khac trong python de dang
sklearn cung cap cac phuong phap de dang de bieu dien du lieu


Chi tiet tung thu vien
1. Numpy
axis0: hang
axis1: cot
axis 2: do sau
khi lam numpy can xac dinh dung shape

array.shape():
VD_1: axis 0 -> [1,2,3] -> shape(3,)

VD_2: list = [[1,2,3],
               [4,5,6 ]
    axis 0 = [1,2,3] va [4,5,6]
    axis 1 = [1,4], [2,5], [3,6]
    -> shape(2,3)

dinh dang anh den trang : mang 2 chieu
dinh dang anh mau: mang 3 chieu
dinh dang cuon phim: mang 4 chieu ( bao gom chieu thoi gian la chieu thu 4)

array.reshape():
Code: new_array = np.old_array.reshape()
khi lam viec voi numpy array se co rat nhieu truong hop chung ta can thay doi shape cua array


np.concatenate((a,b), 1):
method tren giup ghep 2 array lai voi nhau
neu axis = 1 thi 2 hoac nhieu array se duoc ghep noi voi nhau, xep theo hang
neu axis = 0 thi 2 hoac nhieu array se xep chong len nhau, xep theo cot


np.array.split(parameter): dung de chia 1 mang thanh nhieu mang con coc kich thuoc bang nhau hoac gan bang nhau
khi co 1 array va ta muon tach ra lam parameter array thi chi can nhap gia tri cua parameter la duoc
VD chung ta co 1 array va muon tach array do ra lam 2 array con, thi nhap paramter = 2



2.Pandas: la thu vien dung de xu ly cac string ,van ban, chuoi ky tu
Pandas gom 2 phan chinh: Series va DataFrame
Series: la cac column don le trong 1 bang
DataFrame: la cac bang, duoc tap hop boi nhieu column (series)

input cua pandas: list, dictionary, numpy array,...


how to sort in pandas
_sort by values:
data_sort = data.sort_values(by = ['column'], ascending = False/True)
ascending = False : sap xep gia tri giam dan
ascending = True: sap xep gia tri tang dan

"""
# import numpy as np
# # b = [[1,3,4,5],
# #      [6,7,8,10],
# #      [9,10,11,14]]
# #
# # c = [[20,21,22,23],
# #      [4,5,6,29],
# #      [7,8,9,30]]
# #
# # print(np.concatenate((b,c),0))
#
# #split array
# array = [1,2,3,4,5,6,7,8,9,10]
# array = np.array(array)
# result = np.split(array, 2)
# print(result)


### scikit-learn(sklearn): la 1 thu vien manh me nhat danh cho cac thuat toan machine learning duoc viet tren ngon ngu Python
"""
bai toan phan loai (classification): label cua input data duoc chia thanh 1 so huu han nhom
bai toan regression : label khong duoc chia thanh cac nhom ma la 1 gia tri thuc cu the
bai toan clustering: phan nhom toan bo du lieu thanh cac nhom nho dua tren su lien quan giua cac du lieu trong moi nhom 
bai toan dimensionality reduction: cac ky thuat, thuat toan lam giam so chieu cua du lieu 

chuan hoa du lieu: bien doi tat ca du lieu ve cung 1 thang do 

AI engineer se duoc thue de xac dinh cac co hoi cho cac doanh nghiep phat trien tren 1 linh vuc + AI
Ai engineer thi mang nao cung  can biet chi la khong qua chuyen vao mang nao ca

Deep Learning engineer:tap trung phat trien 1 thuat toan ve hoc va dua vao mang than kinh phuc tap 
data analytic: chi phan tich du lieu
data scientist: dua ra chien luoc, dua ra du doan trong tuong lai vi data scientist co dong cham den machine learning va deep learning 

big data va data truyen thong khac nhau nhu the nao :
big data: toc do xu ly nhanh , gan voi thoi gian thuc, dinh dang cua big data se bao gom text, video, image, ....., quy mo du lieu lon
data truyen thong: toc do xu ly kha thap , dinh dang cua data la text, quy mo du lieu nho hon big data



#MACHINE LEARINNG/DEEP LEARNING/NLP/COMPUTER VISION PIPELINE
step1: Data collection <thu thap du lieu>: thuong thi khi lam du an , chung ta se can tu di thu thap du lieu cho du an do
step2: Data statistic <hieu du lieu thong qua thong ke>: chung ta can phai hieu bo du lieu cua chung ta dang noi ve chu de gi, bao gom nhung series nao, kieu du lieu la gi
step3: Data preprocessing <tien xu ly du lieu> : can bien doi du lieu tu dang con nguoi hieu duoc sang dang may hieu duoc ben canh do cung can xu ly nhung du lieu loi hoac khong dung voi gia tri cua series
step4: Data Visualization <truc quan hoa du lieu>: can bien doi du lieu sang dang bieu do de moi nguoi co the hieu duoc 
step5: Model Building <xay dung mo hinh>: training mo hinh voi bo du lieu da co
step6: Model Evaluation <danh gia mo hinh>: kiem tra xem performance cua mo hinh da tot chua
step7: Model Deployment <trien khai mo hinh> : trien khai mo hinh ra ngoai thuc te

buoc kho nhat va quan trong nhat trong pipeline la step3 < data pepocessing >

Data preprocessing steps
step1: Data cleaning <lam sach data>: loai bo nhung row co gia tri null, gia tri sai hoac khong co gia tri ( missing data ) 
step2: Dimensionality Reduction <giam chieu du lieu>: chung ta se loai bo nhung series tuong tu nhau hoac nhung series khong can thiet de giam chieu du lieu xuong ->cac truong du lieu giong nhau co the gop chung de giam chieu du lieu 
step3: Feature Engineering <lua chon dac tinh>: sau khi giam chieu du lieu , chung ta muon lay ra feature nao quan trong nhat (VD trong bang data cua bai tren chung ta co cac cot series la "Population", "Area", "Density" that ra chung ta khong can giu ca 3 series nay , chung ta chi can giu 2 trong 3 series do la duoc )
step4: Sampling Data <lay mau du lieu> : step nay mo ta viec neu chung ta co 1 tap du lieu va can training cho model , tuy nhien chung ta khong can nhat thiet mang nguyen bo du lieu do vao model -> dieu do nhieu khi dan den viec co the bi overfitting, chung ta chi can lay 1 tap du lieu nho trong do tuy nhien bo du lieu nho do cung phai phan anh duoc phan phoi cua data cha (VD trong bo data cha, phan phoi du lieu la 60 nam -40 nu thi bo du lieu con cung can co phan phoi nhu the)
step5: Data tranformation <bien doi du lieu>: chuyen doi tat ca cac dang du lieu ve chung 1 dang 
step6: Imbalanced data <du lieu mat can bang>: su mat can bang cua du lieu trong cung 1 series (VD: trong bang data ve luong ma da so nhan vien luong chi chuc trieu ma co 2-3 nguoi luong tram trieu )-> mat can bang data 
step7: Final data <du lieu cuoi>

Detail step
step1: Data cleaning : 
- Motivation <vi sao phai co step nay>: phat hien va sua chua nhung sample trong dataset ma du lieu dang bi loi , bi sai kieu du lieu -> can lam de dataset clean
- How does it work ?: phat hien data bi trung (duplicated), chua hoan chinh, chua chinh xac,khong lien quan, data bi trong ( missing data) 
- Solution: co nhieu cach : cach 1 thi se modify/ chinh sua lai data con cach khac se la xoa luon du lieu sai do di 
- Advantage: data se sach hon -> chat luong data tot hon 

Missing data & Noisy Data
- Noisy data: meaningless data, incorrect data, duplicated observations 
-> solution : sort the values,, divide them into "bins" (buckets with the same size), apply a mean/median in each bin, smoothing it

-Missing data: some of the observations in a dataset are blank
-> solution: the simplest solution is to remove that observation, use a global constant to fill that gap, like "NA" or 0, backward/forward fill method is another approach that can be applied , a more robust approach is the use of machine learning algorithms to fill these missing data points

step2: Dimensionality Reduction:
- What is it?: chieu du lieu la moi cot series trong dataframe la 1 chieu du lieu, giam chieu du lieu la chung ta se luoc bot nhung chieu du lieu it quan trong di va chi giu lai nhung chieu du lieu quan trong 

step3: Feature Selection, linear method & non-linear methods:
sau khi giam chieu du lieu xong thi, chung ta se chi chon ra nhung feature quan trong de phan tich 

step 4: Sampling data :
1. Probability sampling <xac suat thong ke>: 
    1.1: Simple random samle: lay du lieu ngau nhien 
    1.2: Systematic sample: lay du lieu voi quy tac duoc dat ra (tat ca du lieu lien quan den quy tac deu se bi lay ra, vi du nhung nhan vien trong cong ty co ID cuoi la so 6 thi deu bi lay ra:6,16, 26,...)
    1.3: Stratified sample : lay ra 1 tep du lieu nho tu du lieu lon (dataset nho van phai mang dac diem tinh phan phoi giong cua data goc , VD: trong cong ty co 1000 nhan vien, nam chiem 800nguoi, nu la 200nguoi ti le dang la 8-2, khi lay ra bo dataset nho cung can tuan theo quy tac do)
    1.4: Cluster sample: lay ra nhom data da duoc chi dinh san
2. Non-probability sampling <khong su dung xac suat thong ke>:    
    2.1: Convenience sample: tim 1 sample thoa man dieu kien ma de bai yeu cau, sau do se tim nhung sample khac co su lien quan den sample truoc do va van thoa man dieu kien (VD: ban can khao sat nhung nguoi vo gia cu, thay vi cu chay lung tung roi hoi ban co phai nguoi vo gia cu khong thi chung ta se di tim 1 nguoi vo gia cu sau do hoi nguoi vo gia cu do co biet nhung nguoi vo gia cu giong nhu nguoi do khong  ) 
    2.2: Purposive sample: dau tien chung ta xac dinh duoc muc tieu can lam la gi, sau do se di tim nhung sample khop hoac gan khop voi muc tieu do de lay ra  
    2.3: Snowball sample: 
    2.4: Quota sample: 

step5: Data transformation:
Chuyen doi data trong cac cot series ve cung 1 khoang de co the training duoc cho mo hinh 

step6: Imbalanced data: (chi ap dung cho bai toan classification, category)
*Luu y: chi mat can bang du lieu trong cung 1 series
- What is it?: mat can bang data la khi trong 1 series gia tri bi lech voi nhau ( VD: trong bang luong nhan vien , moi nguoi ai cung luong tinh don vi la chuc trieu dong nhung co 1-3 nguoi lai co muc luong tinh bang don vi tram trieu dong -> deu do lam mat can bang du lieu)
- Problems of imbalance data: mat can bang data la 1 van de pho bien trong machine learning , no mang toi th thach cho moi tuong quan giua cac feature, 
- solution: suitable evaluation metrics, resample dataset, k-fold cross-validation


Data visualization steps:
step1: Develop your research question : tao bo cau hoi -> chart duoc xay dung de tra loi cho chart do 
step2: Get or create your data 
step3: Clean your data
step4: Choose a chart type
step5: Choose your tool
step6: Prepare data
final: Create chart

Practical Project 1

thu vien scikit-learn
- la thu vien manh me nhat danh cho cac thuat toan hoc may duoc viet tren ngon ngu Python
- cung cap mot tap cac cong cu xu ly cac bai toan machine learning va statistical learning
- co the tuong tac voi cac thu vien khac nhau cho Python 1 cach de dang 
"""