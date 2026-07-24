from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf

from utils.config import RESPONSE_VARS, ALPHA
from utils.export_helpers import save_table, print_apa_table
from utils.stats_helpers import (
    rank_biserial_from_u,
    common_language_effect_size,
    epsilon_squared_kw,
    pairwise_dunn_fallback,
)

def mann_whitney_u ()
    return results

def kruskal_wallis_h ()
    return results

def generalized_linear_model ()
    return results
