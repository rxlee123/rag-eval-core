import pytest
from rag_eval_core import evaluate, read_rows, score


@pytest.mark.parametrize('results,k,recall,rr', [
    ([], 5, 0, 0), (['x'], 1, 0, 0), (['a'], 1, .5, 1),
    (['x','a'], 1, 0, 0), (['x','a'], 2, .5, .5), (['a','b'], 2, 1, 1),
    (['b','b'], 2, .5, 1), (['x','x','b'], 2, .5, .5),
    (['x','y','a','b'], 4, 1, 1/3), ([{'id':'b'},'a'], 2, 1, 1),
])
def test_score(results,k,recall,rr):
    assert score(['a','b'],results,k) == {'recall':recall, 'mrr':rr}


@pytest.mark.parametrize('gold,results,k', [
    ([],[],1), ('a',[],1), (['a','a'],[],1), ([None],[],1), ([' '],[],1),
    (['a'],{},1), (['a'],[{}],1), (['a'],[1],1), (['a'],[''],1),
    (['a'],[],0), (['a'],[],-1), (['a'],[],True), (['a'],[],1.5),
])
def test_bad_score(gold,results,k):
    with pytest.raises(ValueError):
        score(gold,results,k)


@pytest.mark.parametrize('contents', ['', 'bad', '[]', '{}', '{"id":"a"}\n{"id":"a"}'])
def test_bad_jsonl(contents,tmp_path):
    path = tmp_path / 'rows'
    path.write_text(contents)
    with pytest.raises(ValueError):
        read_rows(path)


def test_macro():
    gold = {'1':{'relevant':['a','b']},'2':{'relevant':['c']}}
    runs = {'2':{'results':['c']},'1':{'results':['x','b']}}
    assert evaluate(gold,runs) == {'k':5,'queries':2,'recall':.75,'mrr':.75}
    del runs['1']
    with pytest.raises(ValueError):
        evaluate(gold,runs)
