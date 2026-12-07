import pytest

from stack import Stack


def test_new_stack_is_empty():
    stack = Stack()

    assert stack.is_empty()


def test_push_makes_stack_non_empty():
    stack = Stack()

    stack.push(1)

    assert not stack.is_empty()


def test_pop_returns_last_pushed_item():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.pop() == 2


def test_pop_on_empty_stack_raises_index_error():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()


def test_peek_returns_top_item_without_removing():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.peek() == 2
    assert stack.pop() == 2


def test_peek_on_empty_stack_raises_index_error():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.peek()


def test_size_returns_number_of_items():
    stack = Stack()

    assert stack.size() == 0

    stack.push("a")
    stack.push("b")

    assert stack.size() == 2
