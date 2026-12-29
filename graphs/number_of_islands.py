"""
Number of Islands

Given a grid of '1's (land) and '0's (water), count how many islands
there are. An island is a group of land cells connected horizontally
or vertically (diagonals do NOT count).

Example:
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    -> 3 islands

Approach (DFS flood fill):
    Scan every cell. When we find land ('1') that has not been visited,
    that must be a brand-new island, so increment the count and then
    flood-fill the whole island with DFS, marking each land cell as
    visited (change '1' to '0') so it is never counted again.
    Because each cell is visited at most once, the total work stays
    linear in the size of the grid.

    Note: this version marks cells in place, so the input grid is
    modified. If the caller needs the original grid, copy it first
    or keep a separate `visited` set instead.

Complexity:
    Time:  O(rows * cols) - every cell is examined a constant number of times.
    Space: O(rows * cols) in the worst case for the recursion stack,
           when the whole grid is one island.
"""


def num_islands(grid: list[list[str]]) -> int:
    """Return the number of islands in `grid` (modified in place)."""
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    islands = 0

    def dfs(r: int, c: int) -> None:
        # Stop at the border or on water / already-visited land.
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"  # mark visited so this island is counted once
        # Explore the four neighbours (up, down, left, right).
        dfs(r - 1, c)
        dfs(r + 1, c)
        dfs(r, c - 1)
        dfs(r, c + 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1   # found a new island
                dfs(r, c)      # sink it so it is not counted again

    return islands


if __name__ == "__main__":
    # Self-checks
    assert num_islands([]) == 0
    assert num_islands([["0", "0"], ["0", "0"]]) == 0
    assert num_islands([["1"]]) == 1
    assert num_islands([
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ]) == 1
    assert num_islands([
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]) == 3
    # Diagonal land cells are separate islands.
    assert num_islands([
        ["1", "0"],
        ["0", "1"],
    ]) == 2
    print("All self-checks passed.")
