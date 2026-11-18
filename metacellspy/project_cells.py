"""
Project cells onto an atlas. See the Julia
`documentation <https://tanaylab.github.io/Metacells.jl/v0.1.0/project_cells.html>`__ for details.
"""

# Some computations here take the same keywords as ones in ``sharpen_metacells.py``, which makes the shared wrapping
# idiom look like duplicated code. The same disable is in that file, since the check needs both sides to report it.
# pylint: disable=duplicate-code

from dafpy import DafReader
from dafpy import DafWriter

from .julia_import import DEFAULT
from .julia_import import DefaultValue
from .julia_import import _given
from .julia_import import jl

__all__ = [
    "compute_cells_projection",
    "compute_matrix_of_correlation_between_neighborhood_cells_and_projected_metacells_per_gene_per_projected_block",
    "compute_tensor_of_UMIs_per_block_per_module_per_metacell",
    "compute_vector_of_correlation_between_cells_and_projected_metacells",
]


def compute_cells_projection(
    *,
    query_daf: DafWriter,
    atlas_daf: DafReader,
    gene_fraction_regularization: float | DefaultValue = DEFAULT,
    std_UMIs_regularization: float | DefaultValue = DEFAULT,
    min_outlier_fold: float | DefaultValue = DEFAULT,
    min_foreign_outlier_fold: float | DefaultValue = DEFAULT,
    outlier_UMIs_regularization: float | DefaultValue = DEFAULT,
    outlier_min_significant_UMIs: int | DefaultValue = DEFAULT,
    max_modules_z_score: float | DefaultValue = DEFAULT,
    overwrite: bool | DefaultValue = DEFAULT,
) -> None:
    """
    Compute and set ``vector_of_projected_metacell_per_cell``, ``vector_of_projected_block_per_cell``,
    ``vector_of_projected_modules_z_score_per_cell`` and ``vector_of_is_deviant_per_cell``. See the Julia
    `documentation <https://tanaylab.github.io/Metacells.jl/v0.1.0/project_cells.html#Metacells.ProjectCells.compute_cells_projection!>`__
    for details.
    """
    jl.Metacells.compute_cells_projection_b(
        query_daf=query_daf,
        atlas_daf=atlas_daf,
        **_given(
            gene_fraction_regularization=gene_fraction_regularization,
            std_UMIs_regularization=std_UMIs_regularization,
            min_outlier_fold=min_outlier_fold,
            min_foreign_outlier_fold=min_foreign_outlier_fold,
            outlier_UMIs_regularization=outlier_UMIs_regularization,
            outlier_min_significant_UMIs=outlier_min_significant_UMIs,
            max_modules_z_score=max_modules_z_score,
            overwrite=overwrite,
        ),
    )


def compute_matrix_of_correlation_between_neighborhood_cells_and_projected_metacells_per_gene_per_projected_block(
    *,
    query_daf: DafWriter,
    atlas_daf: DafReader,
    gene_fraction_regularization: float | DefaultValue = DEFAULT,
    min_neighborhood_query_cells: int | DefaultValue = DEFAULT,
    overwrite: bool | DefaultValue = DEFAULT,
    bin: int | None | DefaultValue = DEFAULT,  # pylint: disable=redefined-builtin
) -> None:
    """
    Compute and set
    ``matrix_of_correlation_between_neighborhood_cells_and_projected_metacells_per_gene_per_projected_block``. See the
    Julia
    `documentation <https://tanaylab.github.io/Metacells.jl/v0.1.0/project_cells.html#Metacells.ProjectCells.compute_matrix_of_correlation_between_neighborhood_cells_and_projected_metacells_per_gene_per_projected_block!>`__
    for details.
    """
    jl.Metacells.compute_matrix_of_correlation_between_neighborhood_cells_and_projected_metacells_per_gene_per_projected_block_b(
        query_daf=query_daf,
        atlas_daf=atlas_daf,
        **_given(
            gene_fraction_regularization=gene_fraction_regularization,
            min_neighborhood_query_cells=min_neighborhood_query_cells,
            overwrite=overwrite,
            bin=bin,
        ),
    )


def compute_tensor_of_UMIs_per_block_per_module_per_metacell(  # pylint: disable=invalid-name
    daf: DafWriter,
    *,
    overwrite: bool | DefaultValue = DEFAULT,
) -> None:
    """
    Compute and set ``tensor_of_UMIs_per_block_per_module_per_metacell``. See the Julia
    `documentation <https://tanaylab.github.io/Metacells.jl/v0.1.0/project_cells.html#Metacells.ProjectCells.compute_tensor_of_UMIs_per_block_per_module_per_metacell!>`__
    for details.
    """
    jl.Metacells.compute_tensor_of_UMIs_per_block_per_module_per_metacell_b(
        daf,
        **_given(
            overwrite=overwrite,
        ),
    )


def compute_vector_of_correlation_between_cells_and_projected_metacells(
    *,
    query_daf: DafWriter,
    atlas_daf: DafReader,
    gene_fraction_regularization: float | DefaultValue = DEFAULT,
    overwrite: bool | DefaultValue = DEFAULT,
) -> None:
    """
    Compute and set (in query) ``vector_of_correlation_between_cells_and_projected_metacells_per_gene``. See the Julia
    `documentation <https://tanaylab.github.io/Metacells.jl/v0.1.0/project_cells.html#Metacells.ProjectCells.compute_vector_of_correlation_between_cells_and_projected_metacells!>`__
    for details.
    """
    jl.Metacells.compute_vector_of_correlation_between_cells_and_projected_metacells_b(
        query_daf=query_daf,
        atlas_daf=atlas_daf,
        **_given(
            gene_fraction_regularization=gene_fraction_regularization,
            overwrite=overwrite,
        ),
    )
