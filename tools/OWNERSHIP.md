# Ownership

Owns the board tool, the allocator, and the generators (repo graph, CODEOWNERS, exports). Tools hold no state of their own, with one declared exception: the board tool owns board state, which lives with the tool and reaches every other surface only as its stamped generated exports.
