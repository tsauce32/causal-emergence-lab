from causal_emergence_lab.io import load_system
from causal_emergence_lab.search import (
    branching_greedy_search,
    greedy_completion,
    pairwise_merges,
    partition_id,
    singleton_partition,
)


def test_pairwise_merges_return_one_step_coarsenings():
    merges = pairwise_merges(singleton_partition(4))

    assert len(merges) == 6
    assert [[0, 1], [2], [3]] in merges
    assert [[0], [1], [2, 3]] in merges


def test_partition_ids_remain_compact_for_existing_fixtures_and_unambiguous_above_nine():
    assert partition_id([[0, 1], [2, 3]]) == "01|23"
    assert partition_id([[1, 2, 13]]) == "1,2,13"
    assert partition_id([[12, 13]]) == "12,13"
    assert partition_id([[1, 2, 13]]) != partition_id([[12, 13]])


def test_greedy_completion_recovers_two_block_macro_scale():
    system = load_system("two_block_noisy_4")
    path = greedy_completion(system["microscale"]["tpm"])

    assert [step["partition_id"] for step in path] == [
        "0|1|2|3",
        "01|2|3",
        "01|23",
        "0123",
    ]
    assert path[2]["blocks"] == [[0, 1], [2, 3]]
    assert path[2]["deltaCP"] > 0.0
