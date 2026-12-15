
from sklearn.model_selection import cross_validate
from sklearn.pipeline import Pipeline

from src.preprocessing import build_preprocessor


def build_model_pipeline(estimator, scale_numeric=False):
    """
    Construct a complete modeling pipeline.

    Preprocessing is fitted independently within each
    cross-validation training fold.
    """
    return Pipeline(
        steps=[
            (
                "preprocessor",
                build_preprocessor(scale_numeric=scale_numeric),
            ),
            ("model", estimator),
        ]
    )


def evaluate_model(model, X, y, cv, scoring, n_jobs=-1):
    """
    Evaluate an estimator or complete pipeline using cross-validation.

    Returns mean and standard deviation for each scoring metric.
    """
    results = cross_validate(
        model,
        X,
        y,
        cv=cv,
        scoring=scoring,
        return_train_score=False,
        n_jobs=n_jobs,
    )

    return {
        metric: {
            "mean": results[f"test_{metric}"].mean(),
            "std": results[f"test_{metric}"].std(),
        }
        for metric in scoring
    }
