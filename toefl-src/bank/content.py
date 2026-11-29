import os as _os
HERE=_os.path.dirname(_os.path.abspath(__file__)); APP=_os.path.normpath(_os.path.join(HERE,'..','..','toefl'))
import json

def mc(q, opts, why):
    return {"q": q, "opts": opts, "a": 0, "why": why}

CW = [
 {"id":"cw1","lvl":"m","mock":"m1","title":"Bees","text":"Bees are among the most important pollinators on Earth. As they move from flower to flower, they car[ry] pollen th[at] helps pla[nts] produce fru[it] and seeds. Many cr[ops] that hum[ans] depend on, such as apples and almonds, wou[ld] produce mu[ch] less with[out] them. In rec[ent] decades, however, bee populations have declined in many regions."},
 {"id":"cw2","lvl":"h","mock":"hard","title":"Coral reefs","text":"Coral reefs cover less than one percent of the ocean floor, yet they support roughly a quarter of all marine species. Th[eir] complex struc[tures] provide shel[ter] and breed[ing] grounds f[or] countless fi[sh]. Howe[ver], rising wat[er] temperatures ca[use] corals t[o] expel the algae living in their tissues, a process known as bleaching."},
 {"id":"cw3","lvl":"e","mock":"easy","title":"Coffee","text":"Many people drink coffee every morning. Coffee con[tains] caffeine, wh[ich] helps peo[ple] feel mo[re] awake. How[ever], too mu[ch] caffeine c[an] make it har[d] to sle[ep] at ni[ght]."},
 {"id":"cw4","lvl":"m","title":"Sleep and learning","text":"Sleep plays a central role in learning. During sleep, the brain rev[iews] information gath[ered] during the day. Stud[ies] show that stud[ents] who sleep we[ll] after studying remem[ber] more th[an] those who stay up late. Sleep al[so] helps the brain rem[ove] was[te] products, which may protect long-term health."},
 {"id":"cw5","lvl":"m","title":"The printing press","text":"The printing press transformed the way information spread in Europe. Bef[ore] its inven[tion], books we[re] copied b[y] hand, wh[ich] made th[em] rare a[nd] expensive. Wi[th] the ne[w] machines, prin[ters] could produce hundreds of copies quickly."},
 {"id":"cw6","lvl":"h","title":"Bilingualism","text":"Bilingualism appears to influence cognition in subtle ways. Rese[archers] have fou[nd] that peo[ple] who reg[ularly] switch betw[een] languages of[ten] perform be[tter] on tas[ks] requiring atten[tion] cont[rol]. However, these effects remain debated among scientists."},
]

DL = [
 {"id":"dl1","lvl":"m","mock":"m1","title":"Campus Library: Holiday Hours","text":"The Main Library will close at 6 p.m. from December 20 to January 3. The 24-hour study room on the first floor will remain open to students with a valid ID card. Books borrowed during this period are due January 10. Laptop loans will be suspended until classes resume.","qs":[
  mc("What is true about the study room?",["It stays open for students with an ID card.","It closes at 6 p.m.","It requires a reservation.","It is moving to the second floor."],"스터디룸은 'remain open to students with a valid ID card'라고 했어요. 6시에 닫는 건 도서관 본관이에요."),
  mc("When are books borrowed during the break due?",["January 10","December 20","January 3","When classes resume"],"'Books borrowed during this period are due January 10.' 날짜 문제는 지문의 숫자를 정확히 대조하세요."),
  mc("Which service will NOT be available during the break?",["Laptop loans","Book borrowing","The study room","ID card checks"],"'Laptop loans will be suspended'에서 suspended는 '일시 중단'이라는 뜻이에요. NOT 문제는 지문에서 부정 표현을 찾으세요.")]},
 {"id":"dl2","lvl":"h","mock":"hard","title":"Parking Permit Renewal: Faculty and Staff","text":"Annual parking permits expire on August 31. Renewals submitted online before August 15 receive a 10% discount; after that date, the standard rate applies. Employees who switch to the campus shuttle program may cancel their permit at any time and receive a prorated refund for unused months. Note that permits for Lot C will not be renewed, as the lot will close permanently for construction in September; current holders will be reassigned to Lot F.","qs":[
  mc("What will happen to employees who currently park in Lot C?",["They will be moved to a different lot.","They will receive a full refund.","They must join the shuttle program.","They can renew at a discount."],"'current holders will be reassigned to Lot F' → 다른 주차장으로 재배정돼요. reassign = 다시 배정하다."),
  mc("How can an employee pay less for a permit?",["By renewing online before August 15","By renewing after August 31","By parking in Lot F","By paying for several years at once"],"8월 15일 전에 온라인으로 갱신하면 10% 할인이에요. 8월 15일 이후에는 정가(standard rate)예요."),
  mc("What is implied about the shuttle program?",["Joining it can return money for unused parking.","It replaces Lot C permanently.","It is only available in September.","It costs more than a parking permit."],"셔틀로 바꾸면 남은 달만큼 환불(prorated refund)을 받아요. prorated = 남은 기간에 비례해서 계산한.")]},
 {"id":"dl3","lvl":"e","mock":"easy","title":"Yoga in the Park!","text":"Free beginner yoga classes every Saturday at 9 a.m. in Riverside Park, near the fountain. Bring your own mat and water. If it rains, the class will move to the community center gym. No registration needed. Just show up!","qs":[
  mc("Where will the class be held if it rains?",["In the community center gym","Near the fountain","In a different park","It will be canceled"],"'If it rains, the class will move to the community center gym.'"),
  mc("What must participants bring?",["A mat","A registration form","A fee","A towel"],"'Bring your own mat and water.' 등록은 필요 없다(No registration needed)고 했어요.")]},
 {"id":"dl4","lvl":"m","title":"Email: Saturday Food Drive","text":"Hi Maya,\nThanks for signing up to volunteer at Saturday's food drive. Please arrive at the community center by 8:30 a.m. and use the side entrance, since the main door is under repair. Wear closed-toe shoes; we'll provide gloves and water. If you can no longer come, reply by Thursday so we can find a replacement.\nDaniel, Volunteer Coordinator","qs":[
  mc("Why should Maya use the side entrance?",["The main door is being repaired.","It is closer to the parking lot.","Volunteers must sign in there.","The main door opens at 9 a.m."],"'since the main door is under repair' → since가 이유를 나타내요."),
  mc("What is Maya asked to do?",["Wear closed-toe shoes","Bring her own gloves","Bring water for others","Arrive before 8 a.m."],"장갑과 물은 제공(we'll provide)되고, 앞이 막힌 신발(closed-toe shoes)을 신으라고 했어요."),
  mc("What should Maya do if she cannot attend?",["Reply by Thursday","Find her own replacement","Call the community center","Come on Sunday instead"],"'reply by Thursday so we can find a replacement' → 대체 인원은 주최 측이 찾아요.")]},
 {"id":"dl5","lvl":"m","title":"Student Assistant Wanted: Chemistry Department","text":"The Chemistry Department is hiring a student assistant for the spring semester. Duties include preparing lab materials, answering phones, and filing reports. Applicants must be available at least 10 hours per week, including two mornings. Previous lab experience is preferred but not required. To apply, send a résumé and class schedule to the department office by January 5.","qs":[
  mc("What is the main purpose of the notice?",["To advertise a part-time position","To announce a new chemistry course","To explain lab safety rules","To change office hours"],"hiring a student assistant → 학생 아르바이트 모집 공고예요."),
  mc("What is required of applicants?",["Being available two mornings a week","Having previous lab experience","Majoring in chemistry","Working 20 hours per week"],"'at least 10 hours per week, including two mornings'가 필수 조건이에요."),
  mc("What is true about lab experience?",["It is helpful but not necessary.","It is required for all applicants.","It will be provided in January.","It must be listed on the class schedule."],"'preferred but not required' = 있으면 좋지만 필수는 아니에요.")]},
 {"id":"dl6","lvl":"m","title":"Notice from Building Management","text":"Dear residents,\nThe building's elevators will be inspected next Wednesday between 10 a.m. and noon. During the inspection, only one elevator will be in service at a time, so please expect delays. Residents with mobility needs who require assistance should contact the front office by Monday. Thank you for your patience.\nRuth, Building Manager","qs":[
  mc("What will happen next Wednesday?",["Only one elevator will operate at a time.","Both elevators will be closed all day.","New elevators will be installed.","The front office will be closed."],"'only one elevator will be in service at a time' → 한 번에 한 대만 운행해요."),
  mc("Who should contact the front office?",["Residents who need help getting around","Residents who want to move","Anyone using the elevator on Monday","Visitors to the building"],"mobility needs = 거동이 불편함. 이런 주민은 월요일까지 연락해야 해요."),
  mc("What can be inferred about the inspection?",["Residents may have to wait longer than usual.","It will take several days.","It was requested by residents.","It will happen every month."],"'please expect delays' → 평소보다 오래 기다릴 수 있다고 추론할 수 있어요.")]},
]

AP = [
 {"id":"ap1","lvl":"m","mock":"m1","title":"Urban Heat Islands","text":"Cities are often several degrees warmer than surrounding rural areas, a phenomenon known as the urban heat island effect. Dark surfaces such as asphalt and rooftops absorb sunlight during the day and release the stored heat slowly at night. In addition, cities have fewer trees and less exposed soil, so less water evaporates to cool the air. Heat from cars, air conditioners, and factories adds to the problem. To reduce the effect, some cities now paint roofs white, plant street trees, and build \"green roofs\" covered with vegetation. Studies suggest that such measures can noticeably lower local surface temperatures, especially during summer heat waves.","qs":[
  mc("What is the passage mainly about?",["Why cities are warmer than rural areas and how this can be reduced","How rural areas stay cool in summer","The history of asphalt in road building","Why air conditioners are inefficient"],"앞부분은 원인(어두운 표면, 나무 부족, 인공 열), 뒷부분은 해결책이에요. 주제는 두 부분을 모두 포함해야 해요."),
  mc("According to the passage, why does less water evaporate in cities?",["Cities have fewer trees and less exposed soil.","City air contains more pollution.","Rooftops collect rainwater.","Cities receive less rainfall."],"'fewer trees and less exposed soil, so less water evaporates' → so 앞이 원인이에요."),
  mc("The word \"release\" in the passage is closest in meaning to",["give off","store","reflect","measure"],"release the stored heat = 저장된 열을 내보내다. give off = 방출하다."),
  mc("What can be inferred about white roofs?",["They absorb less sunlight than dark roofs.","They are more expensive than green roofs.","They increase evaporation.","They are required by law in most cities."],"어두운 표면이 빛을 흡수해 열을 낸다고 했으니, 흰 지붕은 빛을 덜 흡수한다고 추론할 수 있어요.")]},
 {"id":"ap2","lvl":"h","mock":"hard","title":"The Placebo Effect","text":"A placebo is a treatment with no active ingredient, such as a sugar pill. Remarkably, patients who receive placebos often report real improvements, particularly for symptoms like pain, nausea, and fatigue. Researchers believe this placebo effect arises largely from expectation: when people anticipate relief, the brain may release natural painkillers called endorphins. Context also matters. In some studies, larger pills, injections, and more expensive-looking treatments produced stronger effects than small, cheap-looking ones. Perhaps most surprisingly, a few experiments have found that placebos can work even when patients are told openly that they are taking an inactive pill. These \"open-label\" results challenge the assumption that deception is necessary, though scientists caution that placebos cannot shrink tumors or cure infections, and their benefits are usually limited to how patients feel rather than to the underlying disease.","qs":[
  mc("What is the passage mainly about?",["What the placebo effect is, what may cause it, and its limits","How sugar pills are manufactured","Why doctors should stop using real medicine","The history of endorphin research"],"정의 → 원인(기대, 맥락) → 놀라운 발견 → 한계 순서예요. 전체를 포괄하는 선택지를 고르세요."),
  mc("According to the passage, what may explain the placebo effect?",["Expecting relief may cause the brain to release natural painkillers.","Sugar has a small medical effect.","Patients forget their symptoms over time.","Doctors secretly add real medicine."],"'arises largely from expectation ... the brain may release natural painkillers called endorphins'"),
  mc("The word \"anticipate\" in the passage is closest in meaning to",["expect","refuse","measure","remember"],"anticipate relief = 통증 완화를 기대하다."),
  mc("Why does the author mention expensive-looking treatments?",["To show that context can change how strong the effect is","To argue that placebos should cost more","To criticize drug companies","To explain how injections work"],"'Context also matters.' 다음에 나온 예시예요. 예시 문제는 바로 앞 문장(주장)을 보세요."),
  mc("What do the \"open-label\" results suggest?",["Placebos may help even without deceiving patients.","Placebos can cure infections.","Patients always know when a pill is fake.","Deception makes placebos stop working."],"'challenge the assumption that deception is necessary' → 속이지 않아도 효과가 있을 수 있다는 뜻이에요.")]},
 {"id":"ap3","lvl":"e","mock":"easy","title":"Why Leaves Change Color","text":"In autumn, the leaves of many trees turn yellow, orange, and red. During spring and summer, leaves are green because they contain chlorophyll, a substance that helps plants make food from sunlight. As days become shorter and cooler in the fall, trees stop producing chlorophyll. When the green color fades, other colors that were in the leaves all along, such as yellow and orange, become visible. Some trees, like maples, also produce new red pigments in the fall. Eventually, the leaves fall off, which helps trees save water and energy during the winter.","qs":[
  mc("What is the passage mainly about?",["Why leaves change color and fall in autumn","How maple syrup is made","Why trees need sunlight in summer","How to grow trees in cold places"],"단풍이 드는 이유와 낙엽이 지는 이유를 설명하는 글이에요."),
  mc("Why are leaves green in summer?",["They contain chlorophyll.","They absorb water.","They are cold.","They contain red pigments."],"'leaves are green because they contain chlorophyll'"),
  mc("What happens when trees stop producing chlorophyll?",["Colors already in the leaves become visible.","Leaves turn green again.","Trees produce more food.","Leaves become larger."],"'other colors that were in the leaves all along ... become visible' → all along = 처음부터 계속."),
  mc("According to the passage, why do leaves fall off?",["To help trees save water and energy","Because animals eat them","To make room for new flowers","Because the wind is stronger in autumn"],"마지막 문장: 'which helps trees save water and energy during the winter.'")]},
 {"id":"ap4","lvl":"m","title":"The Domestication of Dogs","text":"Dogs were the first animals domesticated by humans, long before agriculture began. Genetic evidence suggests that dogs descended from an ancient population of wolves, though the exact time and place remain debated. One widely discussed hypothesis proposes that some wolves began scavenging near human camps. Wolves that were less fearful of people gained access to food scraps and gradually became more tolerant of humans. Over many generations, humans may have selected the friendliest animals, leading to changes in both behavior and appearance. Today, dogs read human gestures, such as pointing, better than wolves raised by people, which suggests that domestication shaped their social abilities.","qs":[
  mc("What is the main purpose of the passage?",["To explain a possible origin of dog domestication","To compare dogs and cats as pets","To argue that agriculture caused domestication","To describe how wolves hunt"],"가설 하나(늑대가 사람 주변에서 먹이를 찾음)를 중심으로 개의 가축화 과정을 설명해요."),
  mc("According to the hypothesis, why did some wolves approach human camps?",["To get food scraps","To find shelter from the cold","To avoid other wolves","Because humans trained them"],"'scavenging near human camps ... gained access to food scraps'"),
  mc("The word \"debated\" in the passage is closest in meaning to",["argued about","ignored","proven","forgotten"],"remain debated = 여전히 논쟁 중이다."),
  mc("Why does the author mention pointing?",["To show that domestication affected dogs' social skills","To describe how wolves communicate","To explain how humans hunted with dogs","To prove dogs are smarter than humans"],"'which suggests that domestication shaped their social abilities' → 사회적 능력의 증거로 든 예시예요.")]},
 {"id":"ap5","lvl":"m","title":"Microplastics","text":"Microplastics are plastic fragments smaller than five millimeters. Some are manufactured at that size, such as the tiny beads once common in facial scrubs, but most form when larger items like bottles and bags break down under sunlight and waves. Because they are so small, microplastics are easily carried by wind and water, and they have been found everywhere from deep ocean trenches to mountain snow. Marine animals often mistake them for food. Scientists are still studying the health effects on humans, who may ingest microplastics through seafood, drinking water, and even the air. Several countries have banned microbeads, but reducing the larger plastic waste that breaks down into microplastics remains a far greater challenge.","qs":[
  mc("What is the passage mainly about?",["What microplastics are, where they come from, and why they are hard to control","How to recycle plastic bottles","Why facial scrubs are harmful to skin","How ocean trenches are formed"],"정의 → 발생 → 확산 → 영향 → 대책의 어려움을 다뤄요."),
  mc("According to the passage, where do most microplastics come from?",["The breakdown of larger plastic items","Facial scrubs","Mountain snow","Seafood processing"],"'Some are manufactured ... but most form when larger items ... break down' → but 뒤가 핵심이에요."),
  mc("The word \"ingest\" in the passage is closest in meaning to",["take in","produce","avoid","study"],"ingest = 섭취하다. 해산물, 물, 공기를 통해 몸에 들어오는 것이에요."),
  mc("Why does the author mention mountain snow?",["To show how widely microplastics have spread","To explain how snow forms","To suggest mountains are polluted by tourists","To compare snow and seawater"],"'found everywhere from deep ocean trenches to mountain snow' → 양 극단의 장소로 '어디에나 있다'를 강조해요."),
  mc("What can be inferred from the last sentence?",["Banning microbeads alone will not solve the problem.","Microbeads cause most microplastic pollution.","Plastic waste is no longer increasing.","All countries have banned plastic bags."],"'remains a far greater challenge' → 마이크로비즈 금지만으로는 부족하다는 뜻이에요.")]},
 {"id":"ap6","lvl":"h","title":"The Tragedy of the Commons","text":"In 1968, ecologist Garrett Hardin popularized the idea of the \"tragedy of the commons.\" He described a pasture open to all herders. Each herder gains the full benefit of adding another animal, while the cost of overgrazing is shared by everyone. Acting rationally, each herder keeps adding animals until the pasture is destroyed. Hardin concluded that shared resources would inevitably be overused unless they were privatized or regulated by government. Later research, however, complicated this view. Political economist Elinor Ostrom studied fisheries, forests, and irrigation systems around the world and found that many communities had managed common resources sustainably for centuries. Their success depended on clear boundaries, rules made by the users themselves, and effective ways to monitor and punish violations. Ostrom's work, which earned her a Nobel Prize in 2009, showed that the tragedy is not inevitable.","qs":[
  mc("What is the main purpose of the passage?",["To present an idea and research that challenged it","To explain how to raise animals on a pasture","To argue that all resources should be privatized","To describe the history of the Nobel Prize"],"Hardin의 주장 → 'however' → Ostrom의 반론 구조예요. however는 구조 문제의 핵심 신호예요."),
  mc("According to Hardin, why are shared resources overused?",["Each user gets the full benefit but shares the cost.","Governments encourage overuse.","Herders do not understand the risks.","Pastures are too small."],"'gains the full benefit ... while the cost ... is shared by everyone'"),
  mc("The word \"inevitably\" in the passage is closest in meaning to",["unavoidably","rarely","slowly","fortunately"],"inevitably = 불가피하게, 반드시."),
  mc("Which of the following was NOT mentioned as a factor in successful communities?",["Government ownership of the resource","Clear boundaries","Rules made by the users","Ways to monitor and punish violations"],"성공 요인은 경계, 사용자가 만든 규칙, 감시와 처벌이에요. 정부 소유는 오히려 Hardin의 해결책이에요."),
  mc("How would Ostrom most likely view Hardin's conclusion?",["As too certain that overuse cannot be avoided","As completely correct","As irrelevant to fisheries","As a reason to ban shared resources"],"'the tragedy is not inevitable' → Hardin의 'inevitably'를 정면으로 반박해요.")]},
]

LCR = [
 # mock m1
 {"id":"l1","lvl":"m","mock":"m1","say":"Do you know if the bookstore is still open?","opts":["I think it closes at five.","Yes, I bought two books.","It's next to the cafeteria.","I prefer reading online."],"why":"열려 있는지 묻는 질문에 '5시에 닫는 것 같다'고 간접적으로 답했어요. 위치를 말하는 답은 질문과 맞지 않아요."},
 {"id":"l2","lvl":"m","mock":"m1","say":"Would you mind sending me the notes from today's lecture?","opts":["Sure, I'll email them tonight.","The lecture was really long.","No, I didn't take the bus.","I sent it to the wrong person."],"why":"Would you mind ~? 는 부탁이에요. 'Sure'로 수락하는 답이 자연스러워요."},
 {"id":"l3","lvl":"m","mock":"m1","say":"Why wasn't Professor Lee in class this morning?","opts":["She's at a conference this week.","Class starts at nine.","I'll see you this morning.","Yes, she teaches biology."],"why":"Why 질문에는 이유로 답해요. Yes/No로 시작하는 답은 의문사 질문에 맞지 않아요."},
 {"id":"l4","lvl":"m","mock":"m1","say":"How about meeting at the library instead of the café?","opts":["That works. It's quieter there anyway.","I already ate lunch.","The library has three floors.","I'll have a latte, please."],"why":"How about ~? 는 제안이에요. 동의하면서 이유를 덧붙인 답이 정답이에요."},
 # mock hard
 {"id":"l5","lvl":"h","mock":"hard","say":"Have you registered for next semester's classes yet?","opts":["The system doesn't open for seniors until Monday.","Yes, the classes were great last semester.","I registered my car last week.","Next semester starts in January."],"why":"'아직 못 했다'를 직접 말하지 않고 '시스템이 월요일에 열린다'고 간접적으로 답했어요. 고난도 문제에서 자주 나오는 패턴이에요."},
 {"id":"l6","lvl":"h","mock":"hard","say":"I thought the deadline for the scholarship was today.","opts":["They extended it because the website crashed.","Congratulations on winning it!","The office is on the third floor.","I usually wake up early."],"why":"평서문으로 놀라움이나 의문을 표현했어요. 마감이 연장된 이유를 알려 주는 답이 자연스러워요."},
 {"id":"l7","lvl":"h","mock":"hard","say":"Isn't the chemistry lab supposed to be closed for renovation?","opts":["Only the east wing. The rest is open.","I love chemistry more than biology.","Yes, I closed the window.","The renovation cost a lot of money."],"why":"부정 의문문(Isn't ~?)으로 확인하는 질문이에요. '일부만 닫혔다'고 정보를 정정해 주는 답이 정답이에요."},
 {"id":"l8","lvl":"h","mock":"hard","say":"You're coming to the study group tonight, right?","opts":["I'd planned to, but I have to work a late shift.","The study group studied hard.","Right, turn left at the corner.","Tonight's game starts at eight."],"why":"부가 의문문으로 확인하는 질문이에요. '가려 했지만 못 간다'는 답이 자연스러워요. right를 '오른쪽'으로 쓴 함정에 주의하세요."},
 # mock easy
 {"id":"l9","lvl":"e","mock":"easy","say":"What time does the next bus leave?","opts":["In about ten minutes.","It's a blue bus.","I left my bag at home.","Yes, I take the bus."],"why":"What time 질문에 시간으로 답했어요. leave/left처럼 비슷한 단어로 만든 함정에 주의하세요."},
 {"id":"l10","lvl":"e","mock":"easy","say":"Where can I print my essay?","opts":["There are printers in the computer lab.","My essay is about history.","I printed it yesterday morning.","It's five pages long."],"why":"Where 질문이니 장소로 답해야 해요."},
 {"id":"l11","lvl":"e","mock":"easy","say":"Can I borrow your calculator for the quiz?","opts":["Sure, just give it back after class.","The quiz is on Friday.","I calculated it twice.","Math is my favorite subject."],"why":"빌려 달라는 부탁을 수락하는 답이에요. calculator/calculated처럼 소리가 비슷한 함정에 주의하세요."},
 {"id":"l12","lvl":"e","mock":"easy","say":"How was your trip home over the weekend?","opts":["Great. It was nice to see my family.","I'm going home next weekend.","It takes three hours by train.","Yes, I have a trip."],"why":"How was ~? 는 소감을 묻는 질문이에요. 지난 일이므로 과거형으로 답해요."},
 # practice
 {"id":"l13","lvl":"m","say":"I can't believe the deadline got moved up to Friday.","opts":["I know. I'll have to start tonight.","I moved up to the third floor.","Friday works for lunch.","Yes, the line was long."],"why":"moved up = 앞당겨졌다. 공감하면서 대책을 말하는 답이 자연스러워요."},
 {"id":"l14","lvl":"m","say":"Did you hear back about the internship?","opts":["Not yet. They said by the end of the week.","I heard the music from upstairs.","The internship is in Boston.","Yes, I can hear you clearly."],"why":"hear back = 연락을 받다. hear를 '듣다'로만 해석하면 함정에 빠져요."},
 {"id":"l15","lvl":"m","say":"Would you rather take the stairs or wait for the elevator?","opts":["Let's walk. It's only two floors.","The elevator was built last year.","Yes, I would.","I waited for an hour yesterday."],"why":"A or B 선택 질문에는 Yes/No로 답할 수 없어요. 하나를 고르는 답이 정답이에요."},
 {"id":"l16","lvl":"h","say":"Who's in charge of booking the room for our presentation?","opts":["I thought Maria said she'd do it.","The room has a projector.","We present on Thursday.","I charged my phone last night."],"why":"Who 질문에 사람으로 답했어요. in charge / charged처럼 같은 단어를 쓴 함정에 주의하세요."},
 {"id":"l17","lvl":"m","say":"Shouldn't we ask the professor before changing our topic?","opts":["Good idea. Let's email her today.","The topic is climate change.","I changed my shirt.","The professor teaches at nine."],"why":"Shouldn't we ~? 는 제안이에요. 동의하고 행동을 정하는 답이 자연스러워요."},
 {"id":"l18","lvl":"h","say":"This printer keeps jamming.","opts":["Try the one by the front desk.","I love strawberry jam.","It printed twenty pages.","Yes, it's a new printer."],"why":"불평하는 평서문에는 해결책을 제안하는 답이 자연스러워요. jam(용지 걸림)과 jam(잼)의 동음이의어 함정이에요."},
 {"id":"l19","lvl":"m","say":"Why don't you join us for lunch after the lecture?","opts":["Thanks, but I already have plans.","Because the lecture was long.","I joined the club last year.","Lunch is the best meal."],"why":"Why don't you ~? 는 이유를 묻는 게 아니라 제안이에요. Because로 시작하는 답은 함정이에요."},
 {"id":"l20","lvl":"e","say":"Are these seats taken?","opts":["No, go ahead.","I took the seat yesterday.","These are very comfortable.","Yes, I'm taking chemistry."],"why":"'자리 있나요?'라는 질문이에요. No(비어 있다)로 답하고 앉으라고 권하는 답이 정답이에요."},
]

LC = [
 {"id":"c1","kind":"conv","lvl":"m","mock":"m1","title":"Student and academic advisor","lines":[
  ["S","Hi, I wanted to ask about dropping my statistics class. I'm really falling behind."],
  ["A","I see. The deadline to drop without a grade was last Friday, but you can still withdraw until November thirtieth. You'd get a W on your transcript."],
  ["S","Will that hurt my financial aid?"],
  ["A","Only if you go below twelve credits. How many are you taking?"],
  ["S","Fifteen, including statistics."],
  ["A","Then you'd have twelve, so you're fine. But have you tried the free tutoring center? Many students in that course find it really helpful."],
  ["S","I didn't know about it. Maybe I'll try that first before deciding."]],"qs":[
  mc("Why does the student go to see the advisor?",["To ask about dropping a class","To apply for financial aid","To change her major","To find a part-time job"],"첫 문장에서 'dropping my statistics class'라고 방문 목적을 밝혀요. 대화의 목적은 대부분 앞부분에 나와요."),
  mc("What does the advisor say about withdrawing?",["She would still have enough credits for financial aid.","She would lose her financial aid.","It is too late to withdraw.","She would get a failing grade."],"15학점에서 3학점을 빼도 12학점이라 장학금 기준을 충족해요."),
  mc("What will the student probably do next?",["Try the tutoring center","Withdraw from the class today","Add another class","Talk to her professor about her grade"],"'Maybe I'll try that first before deciding.' → 다음 행동 문제는 마지막 말을 들으세요.")]},
 {"id":"c2","kind":"ann","lvl":"m","mock":"m1","title":"Residence hall announcement","lines":[
  ["N","Attention, residents of Oak Hall. Due to scheduled maintenance, hot water will be unavailable on Tuesday from 9 a.m. to 1 p.m. During this time, showers in Pine Hall will be open to Oak Hall residents. Please also remember that the laundry room will be closed the same morning. We apologize for the inconvenience."]],"qs":[
  mc("What is the main purpose of the announcement?",["To inform residents about a temporary service interruption","To announce a new laundry room","To invite residents to an event","To explain new rules about showers"],"점검 때문에 온수가 일시적으로 끊긴다는 공지예요."),
  mc("What can Oak Hall residents do on Tuesday morning?",["Use the showers in Pine Hall","Do laundry in Pine Hall","Move to a different room","Get hot water after 11 a.m."],"'showers in Pine Hall will be open to Oak Hall residents.' 세탁실은 닫혀요.")]},
 {"id":"c3","kind":"talk","lvl":"m","mock":"m1","title":"Biology: animal migration","lines":[
  ["P","Today let's talk about why some animals migrate. Take the Arctic tern. It travels from the Arctic to the Antarctic and back every year, the longest migration of any animal. Why go so far? The main reason is food. By following the summer in both hemispheres, the tern experiences more daylight than almost any other creature, and long days mean more time to hunt fish. But migration is costly. It uses huge amounts of energy, and birds face storms and predators along the way. So migration only makes sense when the benefits, like more food or safer breeding grounds, outweigh those risks."]],"qs":[
  mc("What is the talk mainly about?",["Why animals migrate, using one example","How Arctic terns build nests","Why fish live in cold water","How storms affect bird populations"],"첫 문장 'why some animals migrate'가 주제예요. 북극제비갈매기는 예시예요."),
  mc("Why does the professor mention the Arctic tern?",["As an example of an extreme migration and its benefits","To show that birds avoid daylight","To compare it with mammals","To explain how predators hunt birds"],"가장 긴 이동을 하는 동물로, 이동의 이점(더 긴 낮, 먹이)을 보여 주는 예시예요."),
  mc("According to the professor, when does migration make sense?",["When the benefits outweigh the risks","Only in the summer","When there are no predators","When animals are young"],"마지막 문장 'only makes sense when the benefits ... outweigh those risks.' outweigh = ~보다 크다.")]},
 {"id":"c4","kind":"conv","lvl":"h","mock":"hard","title":"Student and professor: choosing sources","lines":[
  ["S","Professor Grant, do you have a minute? It's about my paper on renewable energy."],
  ["P","Of course. What's on your mind?"],
  ["S","I found a really interesting article online that says solar panels will be cheaper than coal everywhere within five years. I wanted to build my whole argument around it."],
  ["P","Hmm. Who published it?"],
  ["S","A company website. They make solar panels, actually."],
  ["P","That's worth thinking about. A company selling panels has a reason to be optimistic. I'm not saying the claim is wrong, but you'd want to check it against independent sources, like government energy reports or peer-reviewed studies."],
  ["S","So I shouldn't use it at all?"],
  ["P","You can mention it, but present it as one perspective and say who's behind it. Then compare it with the independent data. That actually makes your paper stronger, because it shows you can evaluate evidence."],
  ["S","That makes sense. I'll look for some government reports this afternoon."]],"qs":[
  mc("Why does the student go to see the professor?",["To get advice about a source for her paper","To ask for a deadline extension","To discuss a job at a solar company","To complain about her grade"],"논문에 쓸 기사(출처)에 대해 상담하러 왔어요."),
  mc("What concern does the professor raise about the article?",["Its publisher may have a reason to be biased.","It is too old to be useful.","It is too technical for the paper.","It contradicts government data."],"태양광 패널 회사가 낸 글이라 낙관적일 이유가 있다고 했어요. 직접 'biased'라고 하지 않아도 의도를 파악해야 해요."),
  mc("What does the professor suggest the student do?",["Compare the claim with independent sources","Remove the article from her paper","Contact the company for more data","Change her topic"],"'check it against independent sources' → 정부 보고서, 동료 평가 연구와 비교하라고 했어요."),
  mc("Why does the professor say, \"That actually makes your paper stronger\"?",["To encourage her to show she can evaluate evidence","To suggest that her paper is already finished","To point out that the article is reliable","To recommend a longer paper"],"'because it shows you can evaluate evidence' → 화자의 의도를 묻는 문제예요.")]},
 {"id":"c5","kind":"talk","lvl":"h","mock":"hard","title":"Psychology: the bystander effect","lines":[
  ["P","In 1968, psychologists John Darley and Bibb Latané ran a now-famous experiment. Participants sat alone in a room, talking over an intercom with what they believed were other students. Suddenly, one of the voices appeared to have a seizure. When participants thought they were the only listener, most rushed out to help. But when they believed four other people could hear the emergency, far fewer acted, and those who did took much longer. Darley and Latané called this diffusion of responsibility. When many people witness a problem, each person feels less personally obligated, assuming someone else will step in. Now, more recent research adds an interesting twist. An analysis of real security camera footage from several cities found that in actual public conflicts, at least one bystander intervened in about ninety percent of cases. So the effect is real in the lab, but in everyday life, a crowd may also mean more potential helpers."]],"qs":[
  mc("What is the talk mainly about?",["How bystanders respond to emergencies and how research on this has developed","How intercoms were used in the 1960s","Why seizures are dangerous","How security cameras reduce crime"],"고전 실험 → 개념 → 최근 연구의 반전 순서예요. 'an interesting twist'가 전환 신호예요."),
  mc("What happened when participants believed others could hear the emergency?",["Fewer of them helped, and they helped more slowly.","All of them helped immediately.","They called the police instead.","They left the experiment."],"'far fewer acted, and those who did took much longer'"),
  mc("What does \"diffusion of responsibility\" refer to?",["Feeling less responsible to act when others are present","Sharing tasks equally in a group","Blaming others for a mistake","Taking responsibility as a leader"],"'each person feels less personally obligated, assuming someone else will step in'"),
  mc("Why does the professor mention security camera footage?",["To suggest that real-life behavior may differ from lab results","To prove the 1968 experiment was fake","To show that cities are dangerous","To explain how the experiment was recorded"],"실제 상황에서는 약 90%의 경우에 누군가 개입했어요. 실험실 결과와 다를 수 있다는 근거예요.")]},
 {"id":"c6","kind":"conv","lvl":"e","mock":"easy","title":"Student and librarian","lines":[
  ["S","Hi, I'd like to reserve a study room for tomorrow afternoon."],
  ["L","Sure. How many people will be in your group?"],
  ["S","Four, including me."],
  ["L","Okay. Our small rooms hold up to four people. Is two to four o'clock all right?"],
  ["S","Perfect. Do the rooms have a screen? We need to practice a presentation."],
  ["L","Room 210 has one. I'll put you there. Just bring your student ID when you check in."],
  ["S","Great, thank you!"]],"qs":[
  mc("What does the student want to do?",["Reserve a study room","Borrow a laptop","Return some books","Print a presentation"],"첫 문장에서 'reserve a study room'이라고 했어요."),
  mc("Why does the student ask about a screen?",["Her group needs to practice a presentation.","She wants to watch a movie.","Her laptop is broken.","The room is too dark."],"'We need to practice a presentation.'"),
  mc("What does the student need to bring?",["Her student ID","A reservation fee","Her own screen","A list of group members"],"'Just bring your student ID when you check in.'")]},
 {"id":"c7","kind":"talk","lvl":"e","mock":"easy","title":"Biology: the honeybee dance","lines":[
  ["P","Honeybees have a clever way of sharing information. When a worker bee finds a good patch of flowers, she flies back to the hive and performs what scientists call the waggle dance. She moves in a figure-eight pattern, shaking her body during the straight part of the dance. The direction of that straight run tells other bees which way to fly, compared with the position of the sun. And the length of the waggle tells them how far away the flowers are. A longer waggle means a longer trip. Using this information, other bees can find the flowers on their own."]],"qs":[
  mc("What is the talk mainly about?",["How bees tell each other where food is","How bees make honey","Why bees live in hives","How flowers attract bees"],"꿀벌이 꽃의 위치 정보를 전달하는 방법(8자 춤)을 설명해요."),
  mc("What does the direction of the dance show?",["Which way to fly, compared with the sun","How many flowers there are","What kind of flowers they are","When to leave the hive"],"'The direction of that straight run tells other bees which way to fly, compared with the position of the sun.'"),
  mc("What does a longer waggle mean?",["The flowers are farther away.","The flowers are better.","The bee is tired.","More bees should stay home."],"'A longer waggle means a longer trip.'")]},
 # practice
 {"id":"c8","kind":"conv","lvl":"e","title":"Two friends: concert tickets","lines":[
  ["M","Hey, are you going to the concert on Friday?"],
  ["W","I really want to, but tickets are forty dollars, and I'm trying to save money this month."],
  ["M","Did you know the student union sells discounted tickets? I got mine for twenty-five."],
  ["W","Really? I had no idea. Are there any left?"],
  ["M","I'm not sure. They were going fast yesterday. You should check this morning."],
  ["W","I have class until eleven, but I'll go right after."]],"qs":[
  mc("What is the woman's problem?",["Concert tickets are too expensive for her.","She has to work on Friday.","She lost her ticket.","She doesn't like the band."],"'tickets are forty dollars, and I'm trying to save money'"),
  mc("What does the man tell the woman?",["She can buy cheaper tickets at the student union.","The concert has been canceled.","He has an extra ticket.","Tickets are sold out."],"student union에서 할인 티켓(25달러)을 판다고 알려 줬어요."),
  mc("What will the woman probably do?",["Go to the student union after her class","Skip her class","Buy a ticket online tonight","Ask the man to buy her a ticket"],"'I have class until eleven, but I'll go right after.'")]},
 {"id":"c9","kind":"conv","lvl":"m","title":"Student and IT help desk","lines":[
  ["S","Hi, my laptop won't connect to the campus Wi-Fi. It worked fine last semester."],
  ["T","Did you change your university password recently?"],
  ["S","Yes, last week. The system made me."],
  ["T","That's probably it. Your laptop is still trying the old password. Go to your network settings, choose 'forget this network,' and then log in again with the new one."],
  ["S","Oh, that's easy. What if it still doesn't work?"],
  ["T","Then bring it here and we'll take a look. We're open until six."]],"qs":[
  mc("What is the student's problem?",["Her laptop cannot connect to the internet on campus.","She forgot her password.","Her laptop screen is broken.","She cannot log in to a class website."],"'my laptop won't connect to the campus Wi-Fi'"),
  mc("What is the most likely cause of the problem?",["The laptop saved her old password.","The Wi-Fi network is down.","Her laptop is too old.","She is not a registered student."],"'Your laptop is still trying the old password.'"),
  mc("What should the student do first?",["Remove the saved network and log in again","Buy a new laptop","Change her password again","Wait until six o'clock"],"'forget this network' 후 새 비밀번호로 다시 로그인하라고 했어요. 그래도 안 되면 가져오라고 했어요.")]},
 {"id":"c10","kind":"ann","lvl":"e","title":"Professor's announcement","lines":[
  ["P","Good morning, everyone. Before we begin today's lecture, a quick reminder: the midterm exam has been moved from Thursday to next Monday because of the university holiday. The exam will still be in this room, and it will cover chapters one through six. I'll hold extra office hours on Friday afternoon for anyone who has questions."]],"qs":[
  mc("What is the main purpose of the announcement?",["To announce a change in the exam date","To introduce a new chapter","To cancel the exam","To change the exam room"],"시험이 목요일에서 월요일로 옮겨졌다는 공지예요. 장소는 그대로예요."),
  mc("What will the professor do on Friday?",["Hold extra office hours","Give a practice exam","Review chapter six in class","Take a holiday"],"'I'll hold extra office hours on Friday afternoon'")]},
 {"id":"c11","kind":"ann","lvl":"e","title":"Bookstore announcement","lines":[
  ["N","Attention, shoppers. The campus bookstore will be closing in fifteen minutes. Please bring your final purchases to the registers at the front. Also, starting tomorrow, all school sweatshirts will be thirty percent off through the end of the week. Thank you for shopping with us."]],"qs":[
  mc("What is the main point of the announcement?",["The store will close soon.","The store is moving.","Textbooks are on sale.","The registers are broken."],"'will be closing in fifteen minutes'"),
  mc("What will happen starting tomorrow?",["Sweatshirts will be discounted.","The store will open earlier.","Textbooks will be thirty percent off.","The store will close for a week."],"'starting tomorrow, all school sweatshirts will be thirty percent off'")]},
 {"id":"c12","kind":"ann","lvl":"m","title":"Library announcement","lines":[
  ["N","Hello, students. Due to a fire alarm test, the library's first and second floors will be closed this Saturday from eight to ten a.m. The third-floor quiet study area will remain open, and you can enter it through the north entrance during that time. We apologize for any inconvenience."]],"qs":[
  mc("Why will parts of the library be closed?",["For a fire alarm test","For cleaning","Because of a holiday","For new carpets"],"'Due to a fire alarm test'"),
  mc("How can students reach the third floor on Saturday morning?",["Through the north entrance","Through the main entrance","By the second-floor stairs","They cannot reach it"],"'you can enter it through the north entrance during that time'")]},
 {"id":"c13","kind":"talk","lvl":"m","title":"Engineering: the Leaning Tower of Pisa","lines":[
  ["P","Let's look at why the Leaning Tower of Pisa leans. Construction began in 1173, and by the time builders reached the third floor, the tower had already started to tilt. The problem was the ground beneath it: soft soil made of clay, sand, and shells, which could not support the heavy stone evenly. Construction then stopped for nearly a century because of wars, and that pause actually helped. It gave the soil time to settle and become firmer. Otherwise, the tower would almost certainly have fallen. In the 1990s, engineers removed soil from under the higher side, and the tower straightened slightly. It's now considered stable for at least the next two hundred years."]],"qs":[
  mc("What is the talk mainly about?",["Why the tower leans and how it was stabilized","Who designed the tower","How wars affected Italian cities","Why stone is used in towers"],"원인(연약한 지반) → 공사 중단의 효과 → 1990년대 보강 공사 순서예요."),
  mc("What caused the tower to lean?",["Soft soil that could not support the weight evenly","An earthquake","Poor-quality stone","Strong winds"],"'soft soil ... which could not support the heavy stone evenly'"),
  mc("Why does the professor mention the pause in construction?",["It let the soil settle, which kept the tower from falling.","It caused the tower to lean more.","It shows that builders ran out of money.","It explains why the tower is short."],"'that pause actually helped ... Otherwise, the tower would almost certainly have fallen.'"),
  mc("What did engineers do in the 1990s?",["Removed soil from under the higher side","Added a new floor","Built a wall around the tower","Moved the tower"],"'removed soil from under the higher side, and the tower straightened slightly'")]},
 {"id":"c14","kind":"talk","lvl":"h","title":"Psychology: anchoring","lines":[
  ["P","When people make estimates, they're often influenced by numbers they've just seen, even irrelevant ones. Psychologists call this anchoring. In a famous study, participants spun a wheel that landed on either ten or sixty-five, and were then asked to estimate the percentage of African countries in the United Nations. Those who saw sixty-five gave much higher estimates than those who saw ten, even though the wheel obviously had nothing to do with the question. Businesses use anchoring all the time. A store might display an expensive item first, so that other prices seem reasonable in comparison. Knowing about anchoring won't make you immune to it, but it can help you pause and question your first estimate."]],"qs":[
  mc("What is the talk mainly about?",["How irrelevant numbers can influence people's estimates","How the United Nations was formed","How stores set their prices","Why people are bad at math"],"anchoring의 정의 → 실험 → 일상 예시 → 조언 순서예요."),
  mc("Why does the professor describe the wheel study?",["To show that an unrelated number affected estimates","To explain how roulette works","To give facts about Africa","To show that people guess randomly"],"'even though the wheel obviously had nothing to do with the question'"),
  mc("Why does a store display an expensive item first, according to the professor?",["To make other prices seem reasonable","To sell that item quickly","To attract wealthy customers","To meet a legal requirement"],"'so that other prices seem reasonable in comparison'"),
  mc("What does the professor suggest?",["Pausing to question first estimates","Avoiding all stores","Never making estimates","Memorizing statistics"],"마지막 문장 'help you pause and question your first estimate'")]},
]

BS = [
 ["b1","Did you finish the reading for tomorrow?","I have not had time to start it yet","m1"],
 ["b2","Where should we meet for the group project?","How about the study room on the second floor","m1"],
 ["b3","Why did you miss the bus this morning?","My alarm did not go off on time","m1"],
 ["b4","What did the professor say about the exam?","She said it will cover chapters five through eight","m1"],
 ["b5","Are you going to the career fair?","I am planning to go after my last class","m1"],
 ["b6","Do you know where the advising office is?","It is right across from the main library","m1"],
 ["b7","Can you tell me what the homework was?","We have to read the article and write a summary","m1"],
 ["b8","Why is the cafeteria so crowded today?","They are giving away free lunch to new students","m1"],
 ["b9","Have you decided which course to take?","I am still trying to decide between two options","m1"],
 ["b10","What did you think of the guest speaker?","Her talk was much more interesting than I expected","m1"],
 ["b11","Could you help me move this weekend?","I would be happy to help on Saturday morning",None],
 ["b12","Do you know when the library closes?","I think it stays open until midnight during finals",None],
 ["b13","How did your presentation go?","It went better than I thought it would",None],
 ["b14","Why didn't you come to the meeting?","Nobody told me that the time had changed",None],
 ["b15","Where did you find that information?","I found it in an article on the university website",None],
 ["b16","Should I take the train or the bus?","The train is faster but it costs a little more",None],
 ["b17","Can you recommend a good place to study?","The quiet room on the third floor is never crowded",None],
 ["b18","What are you doing for spring break?","I am going to visit my grandparents in Chicago",None],
 ["b19","Did the professor accept your late assignment?","She did but she took off a few points",None],
 ["b20","Is it hard to get an appointment at the health center?","You usually need to book at least two days ahead",None],
]

EM = [
 {"id":"e1","mock":"m1","prompt":"You ordered a textbook online for a class, but the wrong edition arrived. Write an email to the bookstore. In your email:\n• explain the problem\n• describe what you ordered\n• ask what they can do to fix it"},
 {"id":"e2","prompt":"Your neighbor has been playing loud music late at night, and you have early classes. Write an email to your neighbor. In your email:\n• introduce yourself\n• explain the problem politely\n• suggest a solution"},
 {"id":"e3","prompt":"You missed your biology class yesterday because you were sick, and there was a short quiz. Write an email to your professor. In your email:\n• explain why you were absent\n• ask how to get the notes from class\n• ask whether you can take the quiz later"},
 {"id":"e4","prompt":"You want to join a campus photography club, but its weekly meeting time conflicts with your part-time job. Write an email to the club president. In your email:\n• express your interest in the club\n• explain the scheduling conflict\n• ask about other ways to take part"},
]

AD = [
 {"id":"d1","mock":"m1","prof":"This week we're discussing technology in education. Some schools now ban smartphones for the entire school day. Do you think this is a good policy? Why or why not?","s1":["Kenji","I support the ban. Phones are a constant distraction, and students check social media instead of listening. Without phones, they would focus better and talk to each other more."],"s2":["Ana","I disagree. Phones can be useful learning tools for looking things up or using educational apps. Instead of banning them, schools should teach students to use them responsibly."]},
 {"id":"d2","prof":"Many cities are trying to reduce traffic. Which is more effective: improving public transportation, or charging drivers a fee to enter the city center?","s1":["Lena","Improving public transportation. If buses and trains are fast and cheap, people will choose them willingly, and nobody feels punished."],"s2":["Omar","Fees work faster. People respond to cost, and the money collected can be used to improve public transit anyway."]},
 {"id":"d3","prof":"Some universities require every student to take at least one course in a field far from their major, such as an engineering student taking art history. Should universities have this requirement? Why or why not?","s1":["Priya","Yes. Employers want people who can think in different ways, and a course outside your field can spark ideas you would never get otherwise."],"s2":["Marcus","I don't think so. Tuition is expensive and schedules are already full. Students should be free to focus on the skills they will actually use in their careers."]},
 {"id":"d4","prof":"Many companies now let employees work from home several days a week. Some say this increases productivity; others say it hurts teamwork and creativity. Which view do you agree with, and why?","s1":["Daniel","Working from home increases productivity. Without a long commute and office interruptions, people have more time and energy for their actual work."],"s2":["Sofia","I think teamwork suffers. Many good ideas come from unplanned conversations in the office, and those rarely happen on video calls."]},
]

LR = [
 {"id":"r1","mock":"m1","title":"Campus recreation center","sents":["Welcome to the campus recreation center.","Please show your student ID at the front desk.","Lockers are available on the lower level.","Towels can be rented for one dollar.","Group fitness classes are free for all students.","The pool is closed on Sunday mornings for cleaning.","If you have any questions, feel free to ask a staff member."]},
 {"id":"r2","title":"University library","sents":["Welcome to the main library.","Quiet study rooms are on the fourth floor.","You can borrow up to twenty books at a time.","Laptops can be checked out at the front desk.","Please keep food and drinks in the café area.","Books must be returned by the date on your receipt.","Ask a librarian if you need help finding research materials."]},
 {"id":"r3","title":"Campus tour","sents":["This is the oldest building on campus.","The student center is straight ahead.","Most first-year students live in these dorms.","The dining hall serves breakfast until ten.","You can catch the free shuttle across the street.","Our science complex opened just three years ago.","Feel free to ask questions as we walk toward the stadium."]},
 {"id":"r4","title":"Science lab safety","sents":["Please put on your safety goggles.","Long hair should be tied back.","Never eat or drink in the laboratory.","Put broken glass in the red container.","Wash your hands before leaving the lab.","Report any spills to the instructor immediately.","The emergency shower is located next to the main exit."]},
]

IV = [
 {"id":"i1","mock":"m1","intro":"A researcher is interviewing students about study habits.","qs":["Thanks for joining. First, can you tell me a little about where you usually study?","Do you prefer studying alone or with other people? Why?","Some people say technology makes it harder to concentrate. What has your experience been?","If your school could change one thing to help students study better, what should it be, and why?"]},
 {"id":"i2","intro":"A researcher is interviewing people about technology in daily life.","qs":["Thanks for taking part. To start, how much time do you usually spend on your phone each day?","What do you use technology for the most, and why?","Do you think children today spend too much time on screens? Why or why not?","Some people predict that most jobs will use artificial intelligence in the future. How do you feel about that?"]},
 {"id":"i3","intro":"A researcher is interviewing people about travel.","qs":["Tell me about a place you have visited that you really enjoyed.","Do you prefer to plan trips carefully or to be spontaneous? Why?","How has tourism affected places you know, in good or bad ways?","Should popular tourist sites limit the number of visitors? Why or why not?"]},
 {"id":"i4","intro":"A researcher is interviewing people about food and cooking.","qs":["How often do you cook at home, and what do you usually make?","Did anyone teach you to cook when you were growing up? Tell me about it.","Do you think schools should teach students how to cook? Why or why not?","Some cities tax sugary drinks to improve public health. Do you think that's a good idea?"]},
]

VOCAB = [
("abundant","풍부한","Fresh water is abundant in this region."),
("accelerate","가속하다","Warm temperatures accelerate the chemical reaction."),
("accommodate","수용하다, 맞추다","The hall can accommodate 300 students."),
("accumulate","축적하다","Sediment accumulates at the bottom of the lake."),
("acquire","얻다, 습득하다","Children acquire language quickly."),
("adapt","적응하다","Some species adapt to cities very well."),
("adequate","충분한","The plants did not receive adequate light."),
("advocate","옹호하다; 지지자","She advocates for cleaner energy."),
("allocate","할당하다","The city allocated funds for new parks."),
("alter","바꾸다","Small changes can alter the results."),
("ambiguous","모호한","The instructions were ambiguous."),
("analogous","유사한","The heart is analogous to a pump."),
("anticipate","예상하다","Researchers anticipate further delays."),
("apparent","분명한; 겉보기의","The cause was not immediately apparent."),
("arbitrary","임의의","The boundary was drawn in an arbitrary way."),
("assess","평가하다","Teachers assess progress every month."),
("assume","가정하다","Many people assume that bigger is better."),
("attribute","~의 탓으로 보다","Scientists attribute the decline to pollution."),
("bias","편향","The survey showed a clear bias."),
("capacity","능력, 용량","The stadium reached full capacity."),
("cease","중단하다","The factory ceased operations in 1990."),
("coherent","일관성 있는","Write a coherent argument."),
("coincide","동시에 일어나다","The festival coincides with the harvest."),
("collapse","붕괴하다","The bridge collapsed during the storm."),
("compensate","보상하다","Nothing can compensate for lost time."),
("comprehensive","포괄적인","The report is comprehensive."),
("comprise","구성하다","The committee comprises five members."),
("concept","개념","Gravity is a difficult concept for children."),
("consequence","결과","Pollution has serious consequences."),
("considerable","상당한","The project required considerable effort."),
("consistent","일관된","The results were consistent across studies."),
("constrain","제한하다","Budget limits constrain the research."),
("contradict","모순되다","The new data contradict earlier findings."),
("controversial","논란이 많은","The policy remains controversial."),
("crucial","중대한","Water is crucial for all life."),
("decline","감소; 감소하다","Bee populations have declined."),
("deliberate","의도적인","It was a deliberate choice."),
("derive","끌어내다, 유래하다","Many words derive from Latin."),
("deteriorate","악화되다","The paintings deteriorated over time."),
("diminish","줄어들다","Its influence diminished after the war."),
("disperse","흩어지다","Seeds are dispersed by the wind."),
("distinct","뚜렷한, 별개의","There are three distinct stages."),
("diverse","다양한","The rainforest has diverse species."),
("dominant","지배적인","Oak is the dominant tree here."),
("eliminate","제거하다","The vaccine eliminated the disease."),
("emerge","나타나다","New patterns emerged from the data."),
("emphasize","강조하다","The professor emphasized this point."),
("enhance","향상시키다","Music can enhance memory."),
("evaluate","평가하다","Evaluate each source carefully."),
("evident","명백한","It was evident that the plan had failed."),
("evolve","진화하다, 발전하다","Birds evolved from dinosaurs."),
("exceed","초과하다","Costs exceeded the budget."),
("exploit","이용하다, 착취하다","They exploited natural resources."),
("facilitate","촉진하다","Technology can facilitate learning."),
("feasible","실현 가능한","The plan is not financially feasible."),
("fluctuate","변동하다","Prices fluctuate from week to week."),
("fundamental","근본적인","This is a fundamental principle."),
("generate","발생시키다","Wind turbines generate electricity."),
("hypothesis","가설","The data support the hypothesis."),
("identical","동일한","The twins are almost identical."),
("implement","실행하다","The school implemented a new policy."),
("implication","함의, 영향","Consider the implications of the study."),
("impose","부과하다","The city imposed a new tax."),
("incentive","동기, 장려책","Discounts are an incentive to buy."),
("indicate","나타내다","Dark clouds indicate rain."),
("inevitable","불가피한","Some change is inevitable."),
("inherent","내재된","Every method has inherent risks."),
("initial","처음의","The initial results were promising."),
("insight","통찰","The study offers new insight."),
("integrate","통합하다","Integrate the two sets of data."),
("intense","강렬한","The heat was intense."),
("interpret","해석하다","Scholars interpret the text differently."),
("intervene","개입하다","A bystander intervened to help."),
("isolate","고립시키다","The island was isolated for centuries."),
("justify","정당화하다","Can you justify the cost?"),
("maintain","유지하다; 주장하다","She maintains that she is right."),
("migrate","이동하다","Birds migrate south in winter."),
("modify","수정하다","We modified the design."),
("monitor","감시하다","Sensors monitor air quality."),
("notion","개념, 생각","The notion of time is complex."),
("obtain","얻다","Researchers obtained new samples."),
("obvious","명백한","The answer seemed obvious."),
("occur","일어나다","Earthquakes occur along fault lines."),
("phenomenon","현상","Rainbows are a natural phenomenon."),
("predominant","두드러진","Rice is the predominant crop."),
("preliminary","예비의","These are preliminary findings."),
("presume","추정하다","We presume the data are accurate."),
("prevalent","널리 퍼진","The disease is prevalent in cities."),
("primary","주된","The primary goal is safety."),
("prohibit","금지하다","Smoking is prohibited here."),
("prominent","저명한, 두드러진","She is a prominent scientist."),
("proportion","비율","A large proportion of students agreed."),
("pursue","추구하다","He pursued a career in medicine."),
("rational","합리적인","Make a rational decision."),
("reinforce","강화하다","Practice reinforces new skills."),
("reluctant","꺼리는","He was reluctant to speak."),
("remarkable","주목할 만한","The results were remarkable."),
("resemble","닮다","The rock resembles a face."),
("restrict","제한하다","The law restricts water use."),
("retain","유지하다, 보유하다","Clay soil retains water."),
("reveal","드러내다","The study revealed a pattern."),
("scarce","부족한","Food was scarce in winter."),
("significant","중요한, 상당한","There was a significant increase."),
("simulate","모의 실험하다","Computers simulate climate change."),
("sophisticated","정교한","They used sophisticated tools."),
("subsequent","그 후의","Subsequent studies confirmed it."),
("substantial","상당한","They made substantial progress."),
("sufficient","충분한","There is sufficient evidence."),
("sustain","지속하다","The soil cannot sustain crops."),
("tolerate","견디다","Cacti tolerate dry conditions."),
("transform","변형시키다","The printing press transformed society."),
("trigger","유발하다","Stress can trigger headaches."),
("ultimately","궁극적으로","Ultimately, the plan succeeded."),
("undergo","겪다","The city underwent rapid change."),
("undermine","약화시키다","Lies undermine trust."),
("uniform","균일한","The temperature was uniform."),
("valid","타당한","That is a valid point."),
("vary","다르다, 변하다","Prices vary by season."),
("vulnerable","취약한","Young plants are vulnerable to frost."),
("widespread","널리 퍼진","The belief is widespread."),
]

bank = {"cw":CW,"dl":DL,"ap":AP,"lcr":LCR,
  "lc":[{**c,"lines":[{"who":w,"text":t} for w,t in c["lines"]]} for c in LC],
  "bs":[{"id":i,"ctx":c,"ans":a,**({"mock":m} if m else {})} for i,c,a,m in BS],
  "em":EM,
  "ad":[{**d,"s1":{"name":d["s1"][0],"text":d["s1"][1]},"s2":{"name":d["s2"][0],"text":d["s2"][1]}} for d in AD],
  "lr":LR,"iv":IV,
  "vocab":[{"w":w,"ko":k,"ex":e} for w,k,e in VOCAB]}
# sanity
import re
for c in CW:
    n=len(re.findall(r"[A-Za-z']+\[[A-Za-z']+\]",c["text"])); assert n==10,(c["id"],n)
ids=set()
for k in ["cw","dl","ap","lcr","lc","bs","em","ad","lr","iv"]:
    for it in bank[k]:
        assert it["id"] not in ids, it["id"]; ids.add(it["id"])
json.dump(bank,open(_os.path.join(APP,"bank.json"),"w"),ensure_ascii=False,separators=(",",":"))
print("ok",{k:len(v) for k,v in bank.items()})
