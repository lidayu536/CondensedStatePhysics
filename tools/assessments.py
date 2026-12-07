"""Render independent choice cards and one shared chapter explorer."""
from html import escape as esc
from course.assessments import quizzes_for

def quiz_card(q,slug,prefix,index,book):
    key=q['key']
    base=prefix+('quiz' if key=='core' else 'quiz-'+key)
    question_id=base+'-question';solution_id=base+'-solution'
    labels=''.join(f'<label><input type="radio" name="{prefix}{slug}-quiz-{key}" value="{i}" required> {chr(65+i)}. {esc(o)}</label>' for i,o in enumerate(q['options']))
    form='' if book else f'<form aria-labelledby="{question_id}"><fieldset><legend>选择一个答案</legend>{labels}</fieldset><button class="button small" type="submit" aria-controls="{solution_id}">检查答案并看推导</button><button type="button" class="text-button quiz-retry">重新作答</button><p class="quiz-result" aria-live="polite"></p></form>'
    choices=''.join(f'<li>{chr(65+i)}. {esc(o)}</li>' for i,o in enumerate(q['options']))
    comparison=''.join(f'<tr><th scope="row" class="{"correct-option" if i==q["answer"] else ""}">{chr(65+i)}. {esc(o)}</th><td>{"正确" if i==q["answer"] else "不正确"}</td><td>{esc(q["reasons"][i])}</td></tr>' for i,o in enumerate(q['options']))
    source=(f'<a href="#{prefix}derive-{q["derive"]}">回看所用公式的正文推导</a> · ' if q['derive'] else '')
    links=f'<p class="solution-visual-link">{source}<a href="#{prefix}quiz-explorer">用本章交互图解继续核对</a></p>'
    return f'<section class="quick-quiz" id="{prefix}quiz-{key}" data-quiz-key="{key}" data-answer="{q["answer"]}" data-explanation="{esc(q["explanation"],quote=True)}"><h3>选择题 {index+1} · {q["kind"]}</h3><p class="quiz-question" id="{question_id}">{esc(q["question"])}</p><ul class="quiz-print-options" {"style=display:block" if book else ""}>{choices}</ul>{form}<details class="quiz-solution" id="{solution_id}"><summary>详细解答与逐项分析</summary><p class="solution-conclusion">正确选项：{chr(65+q["answer"])}。{esc(q["explanation"])}</p>{q["solution"]}<div class="quiz-options-analysis table-scroll"><table><caption>每个选项为什么对或错</caption><thead><tr><th>选项</th><th>判断</th><th>理由</th></tr></thead><tbody>{comparison}</tbody></table></div>{links}</details></section>'

def quiz_bank(chapter,prefix='',book=False):
    slug=chapter['slug'];questions=quizzes_for(chapter)
    nav='<nav class="quiz-nav" aria-label="本章选择题目录">'+''.join(f'<a href="#{prefix}quiz-{q["key"]}">第 {i+1} 题 · {q["kind"]}</a>' for i,q in enumerate(questions))+'</nav>'
    cards=''.join(quiz_card(q,slug,prefix,i,book) for i,q in enumerate(questions))
    explorer=f'<details class="teaching-experiment" id="{prefix}quiz-explorer"><summary>交互图解：先预测，再调参核对</summary><!--teaching:{slug}:{prefix}teaching--></details>'
    return f'<section class="quiz-bank" id="{prefix}selftest"><h2>选择题自测与图解</h2><p class="muted">本章 {len(questions)} 道单选题。先独立作答，再展开公式推理和逐项解释；各题可分别重做，最后用图解改变参数核对。</p>{nav}{cards}{explorer}</section>'
