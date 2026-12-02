import os
import pytest
import yaml

dir_path = os.path.dirname(os.path.realpath(__file__))
student_path = os.path.join(dir_path, "../students")

@pytest.mark.parametrize("s", [s for s in os.listdir(student_path) if
                               s.endswith(".qmd")])

def test_cohort(s):
    '''
    Test that there is a cohort tag.
    Also test that the cohort is A or B, a new letter should be added when later
    cohorts join.
    '''
    with open(os.path.join(student_path, s)) as f:
        content = f.read().split("---")[1]
    data = yaml.safe_load(content)
    assert data["cohort"] in ["A","B"]

@pytest.mark.parametrize("s", [s for s in os.listdir(student_path) if
                               s.endswith(".qmd")])

def test_name(s):
    '''
    Test that there is a name and surname present.
    '''
    with open(os.path.join(student_path, s)) as f:
        content = f.read().split("---")[1]
    data = yaml.safe_load(content)
    assert "name" in data
    assert "surname" in data

@pytest.mark.parametrize("s", [s for s in os.listdir(student_path) if
                               s.endswith(".qmd")])

def test_info(s):
    '''
    Test that there is an info section present.
    '''
    with open(os.path.join(student_path, s)) as f:
        content = f.read().split("---")[1]
    data = yaml.safe_load(content)
    assert "info" in data
