# Lecture scripts. Markup inside example text: {h:..} highlight, {o:..} correct, {x:..} wrong, {b:..} bold, {u:..} blank, {m:..} muted
def title(caps): return {'t':'title','caps':caps}
def facts(rows,caps,h='한눈에 보기'): return {'t':'facts','h':h,'rows':rows,'caps':caps}
def bullets(h,items,caps,kind='num'): return {'t':'bullets','h':h,'items':items,'caps':caps,'kind':kind}
def ex(h,beats,label='예제'): return {'t':'example','h':h,'beats':beats,'label':label}
def B(cap,text=None,q=None,opts=None,audio=None,memo=None,extra=0,player=None):
    return {'cap':cap,'text':text,'q':q,'opts':opts,'audio':audio,'memo':memo,'extra':extra,'player':player}
def end(items,caps): return {'t':'end','items':items,'caps':caps}

L = []

# 1 ---------------------------------------------------------------- Complete the Words
cw_text = lambda a,b,c,d: [
 "Public libraries offer much more than books. "+a+" libraries "+b+" laptops, "+c+" free "+d+", and pro____ quiet pla___ to stu__."]
L.append({'id':'cw','sec':'R','ko':'단어 완성하기','en':'Complete the Words','scenes':[
 title(["읽기 영역의 첫 유형, 단어 완성하기를 배워 볼게요.","짧은 지문 속 단어의 뒷부분을 채워 넣는 문제예요."]),
 facts([('영역','읽기 (Reading)'),('형태','한 문단 속 단어들의 뒷부분 채우기'),('단서','첫 문장은 빈칸 없이 그대로 나와요'),('평가','어휘 · 문법 · 문맥 파악')],
  ["지문 하나에 빈칸이 열 개쯤 나와요.","단어의 앞 글자는 보여 주고, 빠진 뒷부분만 직접 입력해요.","빈칸 길이가 빠진 글자 수의 힌트가 돼요. 꼭 확인하세요."]),
 bullets('4단계 풀이법',['첫 문장으로 주제 잡기','빈칸 앞뒤로 품사 정하기','보이는 철자로 후보 좁히기','시제와 단수·복수 확인'],
  ["1단계, 빈칸이 없는 첫 문장을 읽고 글의 주제를 먼저 잡아요.","2단계, 빈칸 앞뒤를 보고 명사인지 동사인지 품사를 정해요.","3단계, 보이는 앞 글자와 빈칸 길이로 후보 단어를 좁혀요.","4단계, 마지막으로 시제와 단수·복수 어미가 맞는지 확인해요."]),
 ex('예제 풀이',[
  B("첫 문장을 보면 '도서관은 책 이상의 것을 제공한다'가 주제예요.",text=["Public libraries offer much more than books. {u:Ma__} libraries {u:len_} laptops, {u:of___} free {u:class__}, and {u:pro____} quiet {u:pla___} to {u:stu__}."],extra=2),
  B("Ma 다음 두 글자예요. 복수 명사 libraries 앞이니 '많은'이라는 뜻의 Many가 자연스러워요.",text=["Public libraries offer much more than books. {o:Many} libraries {u:len_} laptops, {u:of___} free {u:class__}, and {u:pro____} quiet {u:pla___} to {u:stu__}."]),
  B("libraries가 주어, laptops가 목적어예요. 그 사이는 동사 자리이고 한 글자가 빠졌으니 lend예요.",text=["Public libraries offer much more than books. Many libraries {o:lend} laptops, {u:of___} free {u:class__}, and {u:pro____} quiet {u:pla___} to {u:stu__}."]),
  B("and로 동사가 이어지니 lend와 같은 현재형 offer예요. free 뒤 명사는 복수형 classes예요.",text=["Public libraries offer much more than books. Many libraries lend laptops, {o:offer} free {o:classes}, and {u:pro____} quiet {u:pla___} to {u:stu__}."]),
  B("pro 뒤 네 글자 동사는 provide, quiet 뒤에는 복수 명사 places, to 뒤에는 동사원형 study가 와요.",text=["Public libraries offer much more than books. Many libraries lend laptops, offer free classes, and {o:provide} quiet {o:places} to {o:study}."]),
 ]),
 bullets('자주 하는 실수',['복수형 -s를 빠뜨리기','과거형 -ed, 3인칭 -s 놓치기','철자 하나 틀리기 (오타도 오답)','막힌 칸에서 시간 낭비하기'],
  ["가장 흔한 실수는 복수형 -s를 빠뜨리는 거예요. 앞에 Many나 숫자가 있으면 복수예요.","시제 어미도 자주 놓쳐요. 주변 동사의 시제를 따라가세요.","철자가 하나만 틀려도 오답이에요. 입력한 뒤 한 번 더 보세요.","막히는 칸은 건너뛰고, 끝까지 읽은 뒤 돌아오면 문맥이 더 잘 보여요."],kind='x'),
 end(['주제 → 품사 → 철자 → 시제·수 순서','빈칸 길이를 꼭 확인','어미까지 정확하게 입력'],
  ["오늘 배운 4단계를 기억하세요.","앱의 연습 탭에서 단어 완성하기를 바로 풀어 보세요."]),
]})

# 2 ---------------------------------------------------------------- Read in Daily Life
email = ["{b:Subject: Field trip on Thursday}","Our class trip to the Natural History Museum is confirmed for Thursday. The bus will leave from the front of the science building at 9:15 a.m. sharp, so please arrive ten minutes early. Lunch is not provided, but the museum has a café."]
email_h = ["{b:Subject: Field trip on Thursday}","Our class trip to the Natural History Museum is confirmed for Thursday. The bus will leave from the front of the science building at {h:9:15 a.m. sharp}, so please {h:arrive ten minutes early}. Lunch is not provided, but the museum has a café."]
q2 = "When should students arrive on Thursday?"
L.append({'id':'dl','sec':'R','ko':'일상 지문 읽기','en':'Read in Daily Life','scenes':[
 title(["이번에는 일상 지문 읽기를 배워 볼게요.","공지, 이메일, 안내문처럼 생활 속 짧은 글을 읽고 푸는 문제예요."]),
 facts([('영역','읽기 (Reading)'),('지문','공지 · 이메일 · 광고 · 안내문'),('문제','세부 정보 · 글의 목적 · 추론'),('핵심','필요한 정보를 빠르고 정확하게 찾기')],
  ["캠퍼스 공지나 이메일 같은 짧은 생활 글이 나와요.","대부분 날짜, 시간, 장소, 조건 같은 세부 정보를 묻는 문제예요.","글을 쓴 목적이나 숨은 뜻을 묻는 추론 문제도 나와요."]),
 bullets('4단계 풀이법',['제목과 첫 줄로 글의 목적 파악','문제를 먼저 읽고 찾을 정보 정하기','지문에서 근거 문장 찾기','선택지가 근거를 바꿔 말했는지 대조'],
  ["1단계, 제목과 첫 줄로 이 글이 무엇을 알리는지 먼저 파악해요.","2단계, 문제를 먼저 읽고 지문에서 찾을 정보를 정해요.","3단계, 지문에서 근거가 되는 문장을 찾아요.","4단계, 정답은 근거를 다른 말로 바꿔 표현한 경우가 많아요. 의미가 같은지 대조하세요."]),
 ex('예제 풀이',[
  B("견학 안내 이메일이에요. 문제는 '목요일에 언제 도착해야 하나'를 묻고 있어요.",text=email,q=q2,opts=[('By 9:05 a.m.',''),('At 9:15 a.m. exactly',''),('By 9:30 a.m.',''),('Before lunch','')],extra=3),
  B("근거는 두 군데예요. 버스는 9시 15분 정각에 출발하고, 10분 일찍 오라고 했어요.",text=email_h,q=q2,opts=[('By 9:05 a.m.',''),('At 9:15 a.m. exactly',''),('By 9:30 a.m.',''),('Before lunch','')]),
  B("그래서 정답은 9시 5분이에요. 지문 숫자를 그대로 쓴 9시 15분은 함정이에요.",text=email_h,q=q2,opts=[('By 9:05 a.m.','ok'),('At 9:15 a.m. exactly','bad'),('By 9:30 a.m.',''),('Before lunch','')]),
 ]),
 bullets('자주 나오는 함정',['지문 숫자를 그대로 쓴 선택지','NOT 문제에서 지문에 나온 것 고르기','but · however · note that 뒤 정보 놓치기','추론 문제에서 너무 멀리 나간 선택지'],
  ["지문의 숫자를 그대로 쓴 선택지는 계산이 필요한 문제의 단골 함정이에요.","NOT 문제는 지문에 나온 선택지를 하나씩 지우고 남은 것을 고르세요.","but, however, note that 뒤에 예외나 조건이 나와요. 정답 근거가 자주 숨어 있어요.","추론 문제의 정답은 지문의 사실에서 딱 한 걸음만 나아가요."],kind='x'),
 end(['목적 → 문제 → 근거 → 대조','숫자는 계산이 필요한지 확인','조건과 예외에 밑줄'],["근거를 찾고, 바꿔 말한 선택지를 고르는 연습을 꾸준히 하세요.","앱에서 일상 지문 읽기 8세트로 바로 연습할 수 있어요."]),
]})

# 3 ---------------------------------------------------------------- Academic passage
ap_text = ["Supporters argue that shorter weeks reduce stress and burnout. Critics, however, point out that the model is difficult to apply in industries that require constant coverage, such as hospitals or customer service."]
ap_text_h = ["Supporters argue that shorter weeks reduce stress and burnout. Critics, {b:however}, point out that {h:the model is difficult to apply in industries that require constant coverage}, such as {b:hospitals} or customer service."]
q3 = "Why does the author mention hospitals?"
o3 = ['As an example of a workplace where the model is hard to apply','To show where trials were most successful','To argue that doctors work too much','To compare hospitals and factories']
L.append({'id':'ap','sec':'R','ko':'학술 지문 읽기','en':'Read an Academic Passage','scenes':[
 title(["읽기의 마지막 유형, 학술 지문 읽기예요.","과학, 역사, 사회 같은 교양 주제의 짧은 글을 읽고 문제를 풀어요."]),
 facts([('영역','읽기 (Reading)'),('지문','한두 문단 길이의 학술 글'),('문제','주제 · 세부 · 어휘 · 예시의 목적 · 추론'),('핵심','글의 구조와 신호어 파악')],
  ["대학 교양 수준의 짧은 학술 글이 나와요.","주제, 세부 내용, 어휘, 예시를 든 이유, 추론 문제가 골고루 나와요.","글의 구조를 알려 주는 신호어를 잡는 게 핵심이에요."]),
 bullets('4단계 풀이법',['첫 문장과 마지막 문장으로 주제 잡기','신호어 표시: however · for example','문제 유형에 맞는 근거 위치 찾기','지문과 뜻이 같은 선택지 고르기'],
  ["1단계, 첫 문장과 마지막 문장을 읽으면 글의 주제가 보여요.","2단계, however는 흐름이 바뀌는 신호, for example과 such as는 예시의 신호예요.","3단계, 문제 유형마다 근거가 있는 위치가 달라요. 예시 문제는 예시 바로 앞을 보세요.","4단계, 지문 단어를 그대로 쓴 선택지보다 뜻이 같은 선택지가 정답이에요."]),
 ex('예제 1 · 예시의 목적',[
  B("예시의 목적을 묻는 문제예요. 이런 문제는 예시 바로 앞의 주장 문장을 보면 풀려요.",text=ap_text,q=q3,opts=[(o,'') for o in o3],extra=3),
  B("such as hospitals 앞에 '계속 사람이 있어야 하는 업종에는 적용하기 어렵다'는 주장이 있어요.",text=ap_text_h,q=q3,opts=[(o,'') for o in o3]),
  B("그래서 정답은 '적용하기 어려운 직장의 예'예요. however 뒤가 비판자의 주장이라는 점도 기억하세요.",text=ap_text_h,q=q3,opts=[(o3[0],'ok')]+[(o,'') for o in o3[1:]]),
 ]),
 ex('예제 2 · 어휘',[
  B("어휘 문제는 선택지를 원래 자리에 넣어 보고 뜻이 통하는지 확인해요.",text=["Economists generally agree that more long-term data are needed before drawing {h:firm} conclusions."],q='The word "firm" is closest in meaning to',opts=[('definite',''),('hard',''),('early',''),('positive','')],extra=1),
  B("firm은 '단단한'이라는 뜻도 있지만, 여기서는 '확실한 결론'이에요. 그래서 정답은 definite예요.",text=["Economists generally agree that more long-term data are needed before drawing {h:firm} conclusions."],q='The word "firm" is closest in meaning to',opts=[('definite','ok'),('hard','bad'),('early',''),('positive','')]),
 ]),
 bullets('자주 나오는 함정',['지문 단어를 그대로 쓴 오답','일부만 맞는 주제 선택지','사전 뜻으로만 푼 어휘 문제','지문에 없는 내용까지 추론'],
  ["지문의 단어를 그대로 가져온 선택지는 오히려 오답인 경우가 많아요.","주제 문제에서 한 문단만 설명하는 선택지는 너무 좁아요.","어휘는 문맥 속 뜻을 물어요. 첫 번째 사전 뜻이 함정일 수 있어요.","추론은 지문에서 확인할 수 있는 범위 안에서만 하세요."],kind='x'),
 end(['주제: 첫 문장 + 마지막 문장','예시 문제: 바로 앞 주장','어휘: 넣어서 읽어 보기'],["신호어를 잡으면 학술 지문도 구조가 한눈에 보여요.","앱의 학술 지문 8세트로 연습해 보세요."]),
]})

# 4 ---------------------------------------------------------------- Listen and Choose a Response
o4a=[("Good idea. We can share it.",''),("Because it's expensive.",''),("The textbook has ten chapters.",''),("I split my time between two jobs.",'')]
o4b=[("I missed that class too, actually.",''),("Tuesday works for me.",''),("I hope so too.",''),("The notes were in the bag.",'')]
def st(opts,ok=None,bad=()):
    return [(t,'ok' if i==ok else 'bad' if i in bad else '') for i,(t,_) in enumerate(opts)]
L.append({'id':'lcr','sec':'L','ko':'듣고 응답 고르기','en':'Listen and Choose a Response','scenes':[
 title(["듣기의 첫 유형, 듣고 응답 고르기를 배워 볼게요.","한 문장을 듣고 가장 자연스러운 대답을 고르는 문제예요."]),
 facts([('영역','듣기 (Listening)'),('형태','한 문장 듣고 알맞은 응답 고르기'),('특징','음성은 한 번만 들려줘요'),('핵심','질문의 종류와 의도 파악')],
  ["짧은 한 문장을 듣고, 글로 된 네 개의 응답 중 하나를 골라요.","음성은 한 번만 나오니 첫 단어부터 집중해야 해요.","정답의 열쇠는 질문의 종류와 말하는 사람의 의도예요."]),
 bullets('4단계 풀이법',['첫 단어로 질문 종류 잡기','제안 · 부탁 · 불평 같은 의도 파악','같은 단어 · 비슷한 소리 함정 지우기','간접 응답도 정답일 수 있다'],
  ["1단계, Who, Where, Why 같은 첫 단어로 질문의 종류를 잡아요.","2단계, 질문처럼 들려도 실제로는 제안이나 부탁일 수 있어요. 의도를 파악하세요.","3단계, 질문에 나온 단어를 반복하거나 소리가 비슷한 선택지는 함정이에요.","4단계, 고난도 문제의 정답은 예, 아니요 없이 돌려 말하는 경우가 많아요."]),
 ex('예제 1',[
  B("먼저 들어 보세요.",player='문장 듣기',audio='pl24',opts=o4a,extra=0),
  B("Why로 시작하지만 이유를 묻는 게 아니에요. Why don't we는 '같이 ~하자'는 제안이에요.",text=["{b:Why don't we} split the cost of the textbook?"],opts=st(o4a,bad=(1,))),
  B("그래서 제안에 동의하는 답이 정답이에요. Because로 시작하는 답은 대표적인 함정이에요.",text=["{b:Why don't we} split the cost of the textbook?"],opts=st(o4a,ok=0,bad=(1,))),
 ]),
 ex('예제 2 · 간접 응답',[
  B("이번에는 조금 어려운 문제예요. 들어 보세요.",player='문장 듣기',audio='pl8',opts=o4b),
  B("부탁을 질문이 아니라 평서문으로 했어요. '화요일 노트를 빌리고 싶었다'는 뜻이에요.",text=["I was hoping to {h:borrow your notes} from Tuesday."],opts=o4b),
  B("정답은 '나도 그 수업을 빠졌어'처럼 돌려서 못 빌려준다고 말하는 답이에요. Tuesday를 반복한 답은 함정이에요.",text=["I was hoping to {h:borrow your notes} from Tuesday."],opts=st(o4b,ok=0,bad=(1,))),
 ]),
 bullets('자주 나오는 함정',['질문 단어를 반복한 선택지','비슷한 소리 (jam / jamming)','Why don\'t you ~ = 제안','A or B 질문에 Yes / No로 답한 선택지'],
  ["질문에 나온 단어가 그대로 들어간 선택지는 먼저 의심하세요.","printer is jamming과 strawberry jam처럼 소리가 같은 단어 함정도 자주 나와요.","Why don't you, How about은 이유를 묻는 게 아니라 제안이에요.","A인지 B인지 묻는 선택 의문문에는 Yes나 No로 답할 수 없어요."],kind='x'),
 end(['첫 단어 + 의도','반복 · 소리 함정 지우기','간접 응답에 익숙해지기'],["질문의 의도를 잡으면 간접 응답도 어렵지 않아요.","앱의 응답 고르기 24문제로 귀를 훈련해 보세요."]),
]})

# 5 ---------------------------------------------------------------- Conversation
memo_c=[('목적','발표 날짜를 바꾸고 싶음'),('이유','설문 응답 부족 → 1주 연장'),('교수','sensible (합리적) · 23일로 변경'),('할 일','금요일까지 진행 보고서')]
L.append({'id':'conv','sec':'L','ko':'대화 듣기','en':'Listen to a Conversation','scenes':[
 title(["이번에는 대화 듣기예요.","학생과 교수, 직원, 친구 사이의 대화를 듣고 문제를 풀어요."]),
 facts([('영역','듣기 (Listening)'),('형태','두 사람의 캠퍼스 · 생활 대화'),('문제','목적 · 세부 · 다음 행동 · 화자 의도'),('핵심','대화의 흐름을 따라 메모')],
  ["학생이 교수나 직원을 찾아가거나 친구와 이야기하는 대화가 나와요.","왜 대화하는지, 무엇이 문제인지, 다음에 무엇을 할지를 주로 물어요.","흐름을 따라 키워드만 메모하면 대부분의 문제를 풀 수 있어요."]),
 bullets('대화의 흐름',['처음: 왜 찾아왔나 (목적)','중간: 문제와 원인','해결: 제안과 반응','끝: 다음 행동'],
  ["대화의 목적은 거의 항상 처음 두세 문장에 나와요.","중간에는 무엇이 문제이고 왜 생겼는지가 나와요.","상대방의 제안과 그에 대한 반응을 놓치지 마세요.","다음에 무엇을 할지는 대화의 마지막 부분에 나와요."]),
 ex('예제 · 듣고 메모하기',[
  B("학생과 교수의 대화예요. 들으면서 키워드만 메모해 보세요.",player='대화 듣기',audio='pc2'),
  B("이렇게 메모하면 목적, 이유, 다음 행동 문제를 모두 풀 수 있어요.",memo=memo_c),
  B("다음 행동 문제는 대화의 마지막 부분에서 나와요. 정답은 '진행 보고서 보내기'예요.",memo=memo_c,q="What must the student do by Friday?",opts=[('Send a progress report','ok'),('Finish her presentation',''),('Submit her final paper',''),('Meet with the professor','')]),
 ]),
 bullets('자주 나오는 함정',['대화에 나온 단어를 섞은 오답','제안과 결정을 혼동','화자 의도를 글자 그대로 해석'],
  ["대화에 나온 단어를 섞어 만든 선택지는 내용이 틀린 경우가 많아요.","누가 제안했고 누가 결정했는지 구분하세요.","'That's a sensible decision'처럼 의도를 묻는 문제는 어조와 상황으로 판단해요."],kind='x'),
 end(['목적은 처음에','다음 행동은 끝에','메모는 키워드만'],["흐름을 알면 대화 듣기는 훨씬 쉬워져요.","앱의 대화 듣기 6세트로 연습해 보세요."]),
]})

# 6 ---------------------------------------------------------------- Announcement
memo_a=[('목적','셔틀 노선 변경 안내'),('이유','Main Street 도로 공사'),('대안','Pine Avenue 임시 정류장'),('기간','약 2주'),('정보','시간표는 교통 앱에서')]
L.append({'id':'ann','sec':'L','ko':'공지 듣기','en':'Listen to an Announcement','scenes':[
 title(["이번에는 공지 듣기예요.","캠퍼스 안내 방송이나 교수의 공지를 듣고 문제를 풀어요."]),
 facts([('영역','듣기 (Listening)'),('형태','안내 방송 · 수업 공지'),('문제','공지의 목적 · 시간 · 장소 · 대안'),('핵심','바뀌는 것과 그대로인 것 구분')],
  ["짧은 안내 방송이나 교수의 공지가 나와요.","무엇이 바뀌는지, 언제 어디서인지, 대신 무엇을 해야 하는지를 물어요.","바뀌는 것과 그대로인 것을 구분해서 들으세요."]),
 bullets('4단계 듣기법',['첫 문장: 공지의 목적','바뀌는 것 vs 그대로인 것','instead · please · remember 뒤 요청','숫자 · 장소는 바로 메모'],
  ["공지의 목적은 Attention 다음 첫 문장에 나와요.","무엇이 바뀌고 무엇이 그대로인지 구분하는 문제가 자주 나와요.","instead, please, remember 뒤에는 듣는 사람이 해야 할 일이 나와요.","시간, 날짜, 장소 같은 숫자 정보는 들리는 대로 바로 메모하세요."]),
 ex('예제 · 듣고 메모하기',[
  B("셔틀버스 안내 방송이에요. 들으면서 메모해 보세요.",player='공지 듣기',audio='pa1'),
  B("메모를 정리하면 이렇게 돼요. instead 뒤에 대안이 나왔어요.",memo=memo_a),
  B("정답은 Pine Avenue 임시 정류장이에요. 원래 정류장인 Main Street는 함정이에요.",memo=memo_a,q="Where should passengers wait for the shuttle?",opts=[('At a temporary stop on Pine Avenue','ok'),('At the Main Street stop','bad'),('In front of the library',''),('At the transportation office','')]),
 ]),
 end(['목적은 첫 문장','instead 뒤 대안','숫자는 바로 메모'],["공지는 짧지만 정보가 빽빽해요. 메모 습관이 점수를 좌우해요.","앱의 공지 듣기 6세트로 연습해 보세요."]),
]})

# 7 ---------------------------------------------------------------- Academic Talk
memo_t=[('질문','얼룩말 줄무늬는 왜 있을까?'),('기존 설','포식자 혼란 · 체온 조절'),('실험','줄무늬 옷 → 파리가 착지 실패'),('의미','파리는 질병을 옮김'),('결론','해충을 막는 효과 (다른 역할도 가능)')]
L.append({'id':'talk','sec':'L','ko':'강의 듣기','en':'Listen to an Academic Talk','scenes':[
 title(["듣기의 마지막 유형, 강의 듣기예요.","교수의 짧은 강의를 듣고 주제와 구조를 묻는 문제를 풀어요."]),
 facts([('영역','듣기 (Listening)'),('형태','교수의 짧은 학술 강의'),('문제','주제 · 세부 · 예시의 목적 · 추론'),('핵심','강의의 구조 파악')],
  ["생물, 심리, 역사 같은 주제의 짧은 강의가 나와요.","주제, 세부 내용, 예시를 든 이유, 교수의 생각을 물어요.","강의의 구조를 잡으면 문제가 쉽게 풀려요."]),
 bullets('강의의 흔한 구조',['질문 → 답','이론 → 실험 → 결과','기존 생각 → 새로운 연구','원인 → 결과'],
  ["교수는 질문을 던지고 답하는 방식으로 강의를 시작할 때가 많아요.","이론을 소개하고 실험과 결과로 설명하는 구조도 자주 나와요.","'예전에는 이렇게 생각했지만 최근 연구는 다르다'는 구조는 아주 흔해요.","원인과 결과를 차례로 설명하는 구조도 있어요."]),
 ex('예제 · 구조 메모',[
  B("얼룩말 줄무늬에 관한 강의예요. 구조를 생각하며 들어 보세요.",player='강의 듣기',audio='pt1'),
  B("기존 생각 → 실험 → 의미 → 결론 구조예요. But 다음에 새로운 답이 나왔어요.",memo=memo_t),
  B("예시나 언급의 이유를 묻는 문제예요. 질병 이야기는 파리를 막는 게 왜 중요한지 설명하려고 꺼낸 거예요.",memo=memo_t,q="Why does the professor mention diseases?",opts=[('To explain why avoiding flies is important','ok'),('To show that zebras are often sick',''),('To compare zebras and horses',''),('To describe a different study','')]),
 ]),
 bullets('놓치면 안 되는 신호어',['Today let\'s talk about ~ (주제)','But · However · Now (전환)','For example · Take ~ (예시)','So · That\'s why (결론)'],
  ["Today let's talk about 뒤에 강의의 주제가 나와요.","But, However, Now 뒤에는 새롭거나 중요한 내용이 나와요.","For example이나 Take 뒤의 예시는 앞의 주장을 뒷받침해요.","So나 That's why 뒤에는 결론이 나와요."]),
 end(['주제는 도입에서','구조를 메모','예시는 앞의 주장과 연결'],["구조를 잡는 연습을 하면 긴 강의도 무섭지 않아요.","앱의 강의 듣기 6세트로 연습해 보세요."]),
]})

# 8 ---------------------------------------------------------------- Build a Sentence
words=['to','The','crowded','was','find','library','seat','too','a']
L.append({'id':'bs','sec':'W','ko':'문장 만들기','en':'Build a Sentence','scenes':[
 title(["쓰기 영역의 첫 유형, 문장 만들기를 배워 볼게요.","상대의 말에 대한 대답이 되도록 단어를 순서대로 배열하는 문제예요."]),
 facts([('영역','쓰기 (Writing)'),('형태','주어진 단어로 대답 문장 완성'),('문항','약 10문항'),('평가','문법 · 어순 · 자연스러운 대답')],
  ["한 사람의 말이 주어지고, 그에 대한 대답 문장을 단어 카드로 완성해요.","쓰기 영역 앞부분에 약 10문항이 나와요.","문법과 어순, 그리고 대답으로서 자연스러운지를 평가해요."]),
 bullets('4단계 풀이법',['질문의 시제와 주어 확인','주어 + 동사 먼저 놓기','목적어 → 장소 → 시간 순서','완성 후 소리 내어 읽어 보기'],
  ["1단계, 질문이 과거인지 현재인지, 누구에 대한 질문인지 확인해요.","2단계, 주어와 동사를 먼저 놓으면 나머지가 쉽게 붙어요.","3단계, 영어는 보통 목적어, 장소, 시간 순서로 이어져요.","4단계, 완성한 문장을 속으로 읽어 보고 어색한 곳이 없는지 확인해요."]),
 {'t':'chips','h':'예제 풀이','ctx':'Why are you studying in the hallway?','words':words,'beats':[
  ([],"복도에서 왜 공부하냐는 질문이에요. 이유를 말하는 문장을 만들어야 해요."),
  (['The','library','was'],"주어 The library와 과거 동사 was를 먼저 놓아요."),
  (['The','library','was','too','crowded'],"too 다음에 형용사를 놓아 '너무 붐비는'을 만들어요."),
  (['The','library','was','too','crowded','to','find','a','seat'],"too ~ to ... 구문이에요. '너무 붐벼서 자리를 찾을 수 없었다'가 완성됐어요."),
 ]},
 bullets('자주 나오는 문법 포인트',['too + 형용사 + to 동사원형','have been -ing (현재완료 진행)','간접의문문: where the gym is','부정문: did not + 동사원형'],
  ["too 형용사 to 동사원형은 '너무 ~해서 ~할 수 없다'예요.","How long have you been 질문에는 I have been ~ing로 답해요.","간접의문문은 의문문이 아니라 평서문 어순이에요. where is the gym이 아니라 where the gym is예요.","부정문은 did not 다음에 동사원형이 와요."]),
 end(['주어 + 동사 먼저','시제는 질문을 따라','간접의문문은 평서문 어순'],["어순 감각은 많이 만들어 볼수록 빨라져요.","앱의 문장 만들기 24문항으로 연습해 보세요."]),
]})

# 9 ---------------------------------------------------------------- Write an Email
em_prompt=["{b:Your study group meets every Tuesday, but you have an appointment this week.} Write an email to your group members.","① explain why you can't attend","② describe how you will complete your part","③ suggest another time to meet"]
em_ans=["Hi everyone,","{m:①} I'm sorry, but I won't be able to make it to our study group this Tuesday because I have an appointment that I couldn't reschedule.","{m:②} I don't want to fall behind, so I'll finish my section of the slides by Monday night and upload it to our shared folder.","{m:③} Would it be possible to meet on Thursday afternoon instead? I'm free after 2 p.m.","Thanks for understanding,","Minji"]
em_h=[l for l in em_ans]
L.append({'id':'em','sec':'W','ko':'이메일 쓰기','en':'Write an Email','scenes':[
 title(["이번에는 이메일 쓰기예요.","주어진 상황에 맞게 요구 사항 세 가지를 담아 이메일을 써요."]),
 facts([('영역','쓰기 (Writing)'),('시간','7분'),('형태','상황 설명 + 요구 사항 3개'),('평가','요구 사항 수행 · 어조 · 정확성')],
  ["상황과 함께 이메일에 꼭 들어가야 할 내용 세 가지가 주어져요.","시간은 7분이에요. 보통 100단어 이상 쓰는 것을 목표로 해요.","세 가지를 모두 다뤘는지, 받는 사람에 맞는 어조인지가 중요해요."]),
 bullets('5단계 쓰기 순서',['요구 사항에 번호 붙이기 (30초)','인사 + 목적 한 문장','요구 사항마다 2~3문장','구체적인 정보 넣기','마무리 인사 + 1분 검토'],
  ["먼저 요구 사항 세 개에 번호를 붙여요. 하나라도 빠지면 점수가 크게 깎여요.","인사와 함께 왜 이메일을 쓰는지 한 문장으로 밝혀요.","요구 사항마다 두세 문장씩, 순서대로 써요.","날짜, 시간, 구체적인 계획 같은 정보가 점수를 올려요.","마무리 인사를 쓰고, 마지막 1분은 철자와 문법을 확인해요."]),
 ex('예제 · 문제 읽기',[B("스터디 모임에 못 가게 된 상황이에요. 요구 사항 세 가지에 번호를 붙였어요.",text=em_prompt,extra=3)],label='문제'),
 ex('모범 답안',[
  B("1번, 못 가는 이유를 사과와 함께 밝혀요. because로 이유를 분명히 써요.",text=em_ans[:2],extra=1),
  B("2번, 내 몫을 어떻게 끝낼지 구체적으로 써요. 날짜와 방법이 들어가 있어요.",text=em_ans[:3],extra=1),
  B("3번, 다른 시간을 제안해요. Would it be possible to는 정중한 제안 표현이에요.",text=em_ans,extra=2),
 ],label='답안'),
 bullets('바로 쓰는 표현',["I'm writing to ~","I won't be able to ~ because ~","Would it be possible to ~?","I'd appreciate it if you could ~","Thank you for your understanding."],
  ["I'm writing to는 이메일의 목적을 밝힐 때 써요.","못 하게 된 이유는 I won't be able to ~ because ~로 써요.","정중하게 제안할 때는 Would it be possible to ~?를 써요.","부탁할 때는 I'd appreciate it if you could ~가 좋아요.","마무리는 Thank you for your understanding으로 깔끔하게 끝내요."],kind='quote'),
 end(['요구 사항 3개 모두','구체적인 정보','받는 사람에 맞는 어조'],["앱의 이메일 쓰기에는 템플릿 넣기와 AI 채점이 있어요.","7분 타이머를 켜고 직접 써 본 뒤 첨삭을 받아 보세요."]),
]})

# 10 --------------------------------------------------------------- Academic Discussion
ad_prompt=["{b:Professor:} Should the city spend more money on public parks or on improving roads?","{b:Nora:} Parks improve health and bring the community together.","{b:Raj:} Roads. Everyone uses them every day, and better roads reduce accidents."]
ad_ans=[
 "{h:In my opinion, the city should spend more on public parks.}",
 "{h:The main reason is that} parks benefit people's health in a way roads cannot.",
 "{h:For example,} when a new park opened near my neighborhood, many older residents started walking there every morning, and families finally had a safe place for their kids to play.",
 "{h:I understand Raj's point that} everyone uses roads every day. {h:However,} most roads in our city are already in decent condition, while green space is limited.",
 "{h:For these reasons,} parks are the better use of our limited budget."]
def adbeat(n): return [l if i<n else '' for i,l in enumerate(ad_ans)][:n]
L.append({'id':'ad','sec':'W','ko':'토론 글쓰기','en':'Write for an Academic Discussion','scenes':[
 title(["쓰기의 마지막 유형, 토론 글쓰기예요.","교수의 질문과 두 학생의 의견을 읽고 내 의견을 써요."]),
 facts([('영역','쓰기 (Writing)'),('시간','10분'),('형태','교수 질문 + 학생 2명 의견'),('평가','분명한 입장 · 근거 · 토론 참여 · 언어')],
  ["온라인 수업 토론 게시판 같은 화면이 나와요.","시간은 10분이고, 100단어 이상 쓰는 것이 좋아요.","입장이 분명한지, 근거가 구체적인지, 다른 의견과 대화하는지를 봐요."]),
 bullets('5단계 글 구조',['첫 문장에 내 입장','이유 한 가지','구체적인 예시','다른 학생 의견 언급 + 반박','결론 한 문장'],
  ["첫 문장에서 질문에 대한 내 입장을 분명히 밝혀요.","입장을 뒷받침하는 핵심 이유를 써요.","내 경험이나 구체적인 사례로 예시를 들어요.","다른 학생의 의견을 언급하고 보완하거나 반박하면 토론에 참여하는 글이 돼요.","마지막 한 문장으로 입장을 다시 정리해요."]),
 ex('예제 · 문제 읽기',[B("공원과 도로 중 어디에 예산을 써야 하는지 묻는 문제예요. 두 학생의 의견이 나뉘어 있어요.",text=ad_prompt,extra=3)],label='문제'),
 ex('모범 답안',[
  B("첫 문장에 입장, 다음 문장에 핵심 이유를 써요.",text=ad_ans[:2],extra=1),
  B("For example로 내 동네의 구체적인 경험을 예시로 들어요.",text=ad_ans[:3],extra=2),
  B("Raj의 의견을 먼저 인정한 뒤 However로 반박해요. 토론에 참여하는 느낌이 나요.",text=ad_ans[:4],extra=2),
  B("For these reasons로 결론을 맺어요. 노란 표현만 외워도 구조가 잡혀요.",text=ad_ans,extra=2),
 ],label='답안'),
 end(['입장 → 이유 → 예시 → 반박 → 결론','다른 학생 이름을 언급','10분 안에 100단어 이상'],["앱의 토론 글쓰기에서 템플릿과 AI 채점으로 연습해 보세요.","같은 구조로 여러 주제를 써 보면 시험장에서 바로 써져요."]),
]})

# 11 --------------------------------------------------------------- Listen and Repeat
L.append({'id':'lr','sec':'S','ko':'듣고 따라 말하기','en':'Listen and Repeat','scenes':[
 title(["말하기 영역의 첫 유형, 듣고 따라 말하기예요.","안내 문장을 듣고 그대로 따라 말하는 문제예요."]),
 facts([('영역','말하기 (Speaking)'),('형태','들은 문장을 그대로 따라 말하기'),('문항','7문장 · 점점 길어짐'),('평가','정확성 · 발음 · 유창성')],
  ["캠퍼스 안내처럼 한 장소에서 듣는 문장 일곱 개가 나와요.","뒤로 갈수록 문장이 길어져요.","단어를 빠뜨리지 않고 자연스럽게 말하는지를 평가해요."]),
 bullets('4단계 따라 말하기',['의미 덩어리로 끊어 듣기','듣자마자 속으로 한 번 반복','관사 · 복수형 · 전치사 살리기','틀려도 멈추지 말고 끝까지'],
  ["단어 하나하나가 아니라 의미 덩어리로 끊어서 기억해요.","듣자마자 속으로 한 번 따라 하면 기억이 오래가요.","a, the, 복수형 s, 전치사처럼 작은 단어를 빠뜨리지 마세요.","중간에 틀려도 멈추지 말고 끝까지 말하는 게 점수에 유리해요."]),
 ex('예제 1',[
  B("들어 보세요.",player='문장 듣기',audio='pr1_5'),
  B("세 덩어리로 끊으면 훨씬 쉬워요. 이렇게 끊어서 다시 들어 볼게요.",text=["Guests must sign in {m:/} when they enter {m:/} the building."],audio='pr1_5',player='다시 듣기'),
  B("must sign in의 in, the building의 the를 빠뜨리기 쉬워요.",text=["Guests must sign {h:in} / when they enter / {h:the} building."]),
 ]),
 ex('예제 2 · 긴 문장',[
  B("이번에는 긴 문장이에요.",player='문장 듣기',audio='pr1_6'),
  B("세 덩어리로 끊어서 기억해요. Let ~ know 구조가 핵심이에요.",text=["Let your resident assistant know {m:/} if anything in your room {m:/} is broken."],audio='pr1_6',player='다시 듣기'),
 ]),
 end(['의미 덩어리로 기억','작은 단어까지 정확하게','멈추지 않기'],["앱에서 녹음하면 원문과 비교해서 몇 퍼센트 맞았는지 보여 줘요.","매일 한 세트씩 따라 말하면 듣기 실력도 함께 올라가요."]),
]})

# 12 --------------------------------------------------------------- Take an Interview
iv_ans=["{h:For me, the most difficult part is} listening to native speakers in real conversations.","{h:The main reason is that} they speak much faster than textbook audio, and they connect words together.","{h:For example,} when I first talked to my neighbors here, I often understood only half of what they said.","{h:To improve,} I now watch short videos without subtitles every day.","{h:So overall,} listening is still my biggest challenge, but it's slowly getting better."]
L.append({'id':'iv','sec':'S','ko':'인터뷰 답하기','en':'Take an Interview','scenes':[
 title(["말하기의 마지막 유형, 인터뷰 답하기예요.","연구자가 묻는 질문에 준비 시간 없이 바로 답하는 문제예요."]),
 facts([('영역','말하기 (Speaking)'),('형태','한 주제에 대한 인터뷰 질문 4개'),('시간','질문마다 45초, 준비 시간 없음'),('평가','내용 · 유창성 · 언어 사용')],
  ["한 주제에 대해 개인 경험부터 의견까지 질문 네 개가 이어져요.","질문이 끝나면 준비 시간 없이 바로 45초 동안 답해요.","내용이 질문에 맞는지, 멈추지 않고 말하는지, 표현이 정확한지를 봐요."]),
 bullets('45초 답변 구조',['첫 문장에 바로 답 (5초)','이유 한 가지 (10초)','구체적인 경험 예시 (20초)','마무리 한 문장 (5초)'],
  ["첫 문장에서 질문에 바로 답해요. 생각할 시간이 필요하면 짧은 연결 표현을 쓰세요.","답에 대한 이유를 한 가지 말해요.","가장 많은 시간을 구체적인 경험 예시에 써요.","So overall로 마무리하면 시간 안에 깔끔하게 끝나요."]),
 ex('예제',[
  B("질문을 들어 보세요.",player='질문 듣기',audio='pi1_1'),
  B("'영어를 배울 때 가장 어려운 점'을 묻고 있어요. 첫 문장에 바로 답해요.",text=iv_ans[:2],extra=1),
  B("구체적인 경험이 들어가면 답이 훨씬 설득력 있어져요.",text=iv_ans[:4],extra=2),
  B("So overall로 마무리했어요. 이 정도 길이면 약 40초예요.",text=iv_ans,extra=2),
 ],label='모범 답변'),
 bullets('시간을 버는 연결 표현',["That's a good question. Let me think.","The main reason is that ~","For example, ~","On the other hand, ~","So overall, ~"],
  ["말문이 막히면 That's a good question 같은 표현으로 2~3초를 벌어요.","The main reason is that으로 이유를 시작해요.","For example로 경험을 꺼내요.","반대 측면을 덧붙일 때는 On the other hand를 써요.","So overall로 마무리해요."],kind='quote'),
 end(['답 → 이유 → 예시 → 마무리','예시에 가장 많은 시간','멈추지 않고 이어 말하기'],["앱의 인터뷰 답하기에서 녹음하면 AI가 채점하고 모범 답변을 보여 줘요.","매일 질문 하나씩 45초 답변을 연습해 보세요."]),
]})
