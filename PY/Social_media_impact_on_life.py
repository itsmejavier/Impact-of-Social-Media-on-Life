import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import polars as pl
    import altair as alt
    import json
    import os
    import uuid
    from datetime import datetime

    return alt, json, mo, os, pl


@app.cell
def _(mo):
    mo.vstack([
        mo.Html("<h1>Impact of Social Media on Life</h1>"),
        mo.Html("<p>This dashboard explores associations between social-media usage patterns and life outcomes in the Kaggle survey dataset. Use the filters to compare subgroups; the results are descriptive and do not establish causality.</p>"),
    ])


@app.cell
def _(os):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return (current_dir,)


@app.cell
def _(current_dir, os, pl):
    clean_df = pl.read_csv(
        os.path.join(current_dir, "..", "CSV", "Social_media_impact_on_life_clean.csv")
    ).with_columns(
        pl.when(
            pl.col("Sleep_Quality_Score") == 1
        ).then(
            pl.lit("Very Poor")
        ).when(
            pl.col("Sleep_Quality_Score") == 2
        ).then(
            pl.lit("Poor")
        ).when(
            pl.col("Sleep_Quality_Score") == 3
        ).then(
            pl.lit("Neutral")
        ).when(
            pl.col("Sleep_Quality_Score") == 4
        ).then(
            pl.lit("Good")
        ).when(
            pl.col("Sleep_Quality_Score") == 5
        ).then(
            pl.lit("Excellent")
        ).otherwise(
            None
        ).alias(
            "Sleep_Quality_Category"
        )
    ).fill_nan(None)

    clean_df
    return (clean_df,)


@app.cell
def _(clean_df, mo):
    platform = mo.ui.multiselect(
        options=sorted(clean_df["Primary_Platform"].unique().to_list()),
        value=sorted(clean_df["Primary_Platform"].unique().to_list()),
        label="Primary Platform",
    )
    return (platform,)


@app.cell
def _(clean_df, mo):
    # cell A: widget
    academic_level = mo.ui.multiselect(
        options=sorted(clean_df["Academic_Level"].unique().to_list()),
        value=sorted(clean_df["Academic_Level"].unique().to_list()),
        label="Academic Level",
    )
    return (academic_level,)


@app.cell
def _(clean_df, mo):
    # cell A: widget
    gender = mo.ui.multiselect(
        options=sorted(clean_df["Gender"].unique().to_list()),
        value=sorted(clean_df["Gender"].unique().to_list()),
        label="Gender",
    )
    return (gender,)


@app.cell
def _(clean_df, mo):
    # cell A: widget
    device_type = mo.ui.multiselect(
        options=sorted(clean_df["Device_Type"].unique().to_list()),
        value=sorted(clean_df["Device_Type"].unique().to_list()),
        label="Device Type",
    )
    return (device_type,)


@app.cell
def _(clean_df, mo):
    # cell A: widget
    age_group = mo.ui.multiselect(
        options=sorted(clean_df["Age_Group"].unique().to_list()),
        value=sorted(clean_df["Age_Group"].unique().to_list()),
        label="Age Group",
    )
    return (age_group,)


@app.cell
def _(clean_df, mo):
    # cell A: widget
    daily_usage_cat = mo.ui.multiselect(
        options=sorted(clean_df["Daily_Usage_Category"].unique().to_list()),
        value=sorted(clean_df["Daily_Usage_Category"].unique().to_list()),
        label="Daily Usage Category",
    )
    return (daily_usage_cat,)


@app.cell
def _(clean_df, mo):
    # cell A: widget
    late_night_usage = mo.ui.multiselect(
        options=sorted(clean_df["Late_Night_Usage"].unique().to_list()),
        value=sorted(clean_df["Late_Night_Usage"].unique().to_list()),
        label="Late Night Usage",
    )
    return (late_night_usage,)


@app.cell
def _(
    academic_level,
    age_group,
    clean_df,
    daily_usage_cat,
    device_type,
    gender,
    late_night_usage,
    pl,
    platform,
):
    def pilih(kolom, widget):
        # kalau widget dikosongkan, dimensi ini tidak membatasi data
        return pl.col(kolom).is_in(widget.value) if widget.value else pl.lit(True)

    filtered_df = clean_df.filter(
        pilih("Primary_Platform", platform)
        & pilih("Academic_Level", academic_level)
        & pilih("Gender", gender)
        & pilih("Device_Type", device_type)
        & pilih("Age_Group", age_group)
        & pilih("Daily_Usage_Category", daily_usage_cat)
        & pilih("Late_Night_Usage", late_night_usage)
    )
    return (filtered_df,)


@app.cell
def _(
    academic_level,
    age_group,
    daily_usage_cat,
    device_type,
    gender,
    late_night_usage,
    mo,
    platform,
):
    mo.accordion(
        {
            "Filter": mo.vstack(
                [
                platform, academic_level, gender,
                device_type, age_group, daily_usage_cat, late_night_usage
                ]
            )
        }
    )


@app.cell
def _(filtered_df):
    filtered_df


@app.cell
def _(clean_df, current_dir, filtered_df, json, mo, os, pl):
    def kpi():
        def fmt(x, nd=2, unit=""):
            return "-" if x is None or x != x else f"{x:.{nd}f}{unit}"

        n = filtered_df.height
        stress = filtered_df["Perceived_Stress_Score"].drop_nulls().drop_nans()
        gpa = filtered_df["Academic_Performance_GPA"].drop_nulls().drop_nans()
        benef = (
            filtered_df.filter(pl.col("Overall_Impact") == "Beneficial").height * 100 / n
            if n else None
        )

        kpi_data = {
            "records": n,
            "total_records": clean_df.height,
            "daily_usage": {
                "mean": filtered_df["Daily_Usage_Hours"].mean(),
                "median": filtered_df["Daily_Usage_Hours"].median(),
            },
            "stress": {"mean": stress.mean(), "n_valid": len(stress), "n_total": n},
            "gpa": {"mean": gpa.mean(), "n_valid": len(gpa), "n_total": n},
            "beneficial_pct": benef,
        }

        with open(
            os.path.join(current_dir, "..", "JSON", "kpi_summary.json"),
            "w", encoding="utf-8"
        ) as f:
            json.dump(kpi_data, f, indent=2, ensure_ascii=False)

        kpi_stack = mo.hstack([
            mo.stat(value=f"{n:,}", label="Records",
                    caption=f"of {clean_df.height:,}", bordered=True),
            mo.stat(value=fmt(filtered_df["Daily_Usage_Hours"].mean(), 2, " hours"),
                    label="Average Daily Usage",
                    caption=f"median {fmt(filtered_df['Daily_Usage_Hours'].median(), 2, ' hours')}",
                    bordered=True),
            mo.stat(value=fmt(stress.mean()), label="Average of Perceived Stress Score",
                    caption=f"n = {len(stress):,} of {n:,}", bordered=True),
            mo.stat(value=fmt(gpa.mean()), label="Average GPA",
                    caption=f"n = {len(gpa):,} of {n:,}", bordered=True),
            mo.stat(value=fmt(benef, 1, "%"), label="Beneficial Share", bordered=True),
        ], justify="start", gap=1, wrap=True)

        return kpi_stack

    kpi()


@app.cell
def _(clean_df, mo):
    _total = clean_df.height
    _stress_missing = clean_df["Perceived_Stress_Score"].null_count()
    _gpa_missing = clean_df["Academic_Performance_GPA"].null_count()
    _daily_max = clean_df["Daily_Usage_Hours"].max()
    _gpa_max = clean_df["Academic_Performance_GPA"].max()
    _sleep_min = clean_df["Sleep_Duration_Hours"].min()

    mo.md(
        f"## Notes and Limitations\n\n- **Source:** Kaggle survey dataset *Impact of Social Media on Life*.\n- **Coverage:** {_total:,} records. Missing values are not imputed: Perceived Stress Score has {_stress_missing:,} missing values and Academic Performance GPA has {_gpa_missing:,} missing values.\n- **Interpretation:** Patterns shown are associations in the survey data, not evidence that social-media usage causes an outcome.\n- **Study limitations:** Survey responses may contain self-report and sampling bias; subgroup sizes are limited and should be interpreted cautiously.\n- **Values that may reflect instrument or dataset bounds:** Daily usage reaches {_daily_max:.1f} hours, GPA reaches {_gpa_max:.1f}, and sleep duration is as low as {_sleep_min:.1f} hours. These observed extrema may indicate capped or bounded measurements; they are not proof of a causal or population-wide limit."
    )


@app.cell
def _(filtered_df, mo):
    mo.ui.data_explorer(filtered_df)


@app.cell
def _(filtered_df):
    filtered_df["Academic_Performance_GPA"].drop_nulls().drop_nans()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def daily_usage_gpa_relation():
        # replace _df with your data source
        brush = alt.selection_interval()

        gpa = filtered_df["Academic_Performance_GPA"].drop_nulls().drop_nans()

        _chart_0 = (
            alt.Chart(filtered_df)
            .mark_circle(size=24, opacity=0.30)
            .encode(
                x=alt.X(
                    field='Academic_Performance_GPA', 
                    type='quantitative', 
                    title='Academic Performance (GPA)',
                    scale=alt.Scale(zero=False, nice=True, padding=8)
                ),
                y=alt.Y(
                    field='Daily_Usage_Hours', 
                    type='quantitative', 
                    title='Daily Usage (hours)', 
                    stack=False,
                ),
                color=alt.when(brush).then(
                    alt.Color(field='Age', title='Age (years)', type='quantitative', scale={'scheme': 'reds'}, legend=alt.Legend(type="gradient", gradientOpacity=1, tickMinStep=1))
                ).otherwise(alt.value("lightgray")),
                tooltip=[
                    alt.Tooltip(field='Academic_Performance_GPA', format=',.2f', title='Academic Performance (GPA)'),
                    alt.Tooltip(field='Daily_Usage_Hours', format=',.2f', title='Daily Usage (hours)'),
                    alt.Tooltip(field='Age', title='Age (years)', format=',.0f'),
                    alt.Tooltip(field='Primary_Platform', title='Primary Platform')
                ]
            )
            .add_params(brush)
            .properties(
                width=750,
                title=alt.TitleParams(
                    text="Daily Usage and Academic Performance",
                    subtitle=(
                        f"Observational association; not evidence of causality. "
                        f"n = {len(gpa):,} of {filtered_df.height:,} (records without GPA excluded). "
                        f"LOESS trend line."
                    ),
                ),
            )
        )

        trend = (
            alt.Chart(filtered_df)
            .transform_loess(
                "Academic_Performance_GPA",
                "Daily_Usage_Hours",
                bandwidth=0.5,
            )
            .mark_line(size=3, color='#7e0c11')
            .encode(
                x=alt.X("Academic_Performance_GPA:Q"),
                y=alt.Y(
                    "Daily_Usage_Hours:Q",
                ),
            )
        )

        _chart_1 = alt.layer(_chart_0, trend)

        _chart_2 = alt.Chart(filtered_df).mark_bar(size=20).encode(
            y=alt.Y(
                field='Primary_Platform', 
                title='Primary Platform', 
                type='nominal', 
                scale=alt.Scale(scheme='reds')
            ),
            color=alt.Color(field='Primary_Platform', title='Primary Platform', type='nominal', scale={'scheme': 'reds'}, legend=None),
            x=alt.X(
                field='Primary_Platform', 
                aggregate='count', 
                type='nominal',
                scale=alt.Scale(scheme='reds')
            ),
            tooltip=[
                alt.Tooltip(field='Primary_Platform', title='Count of Records', aggregate='count')
            ],
        ).transform_filter(
            brush
        ).properties(
            width=750
        )

        daily_usage_gpa_relation = (
            (_chart_1 & _chart_2)
            .properties(
                config={
                    'axis': {
                        'grid': True
                    }
                }
            )
            .configure(
                background='transparent' # Removes outer background color
            )
            .configure_axis(
                gridOpacity=0.25
            )
        )

        daily_usage_gpa_relation_json = daily_usage_gpa_relation.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "daily_usage_gpa_relation.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(daily_usage_gpa_relation_json)

        return daily_usage_gpa_relation

    daily_usage_gpa_relation()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def academic_and_platform_comp():
        # replace _df with your data source
        selection = alt.selection_point(fields=['Academic_Level'], bind='legend')

        _chart_1 = (
            alt.Chart(filtered_df)
            .mark_bar()
            .encode(
                x=alt.X(field='Primary_Platform', type='nominal', title='Primary Platform'),
                y=alt.Y(field='Student_ID', type='quantitative', stack=False, aggregate='count'),
                color=alt.Color(field='Academic_Level', title='Academic Level', type='nominal', scale={
                    'scheme': 'reds'
                }),
                opacity=alt.when(selection).then(alt.value(1)).otherwise(alt.value(0.2)),
                tooltip=[
                    alt.Tooltip(field='Primary_Platform', title='Primary Platform'),
                    alt.Tooltip(field='Student_ID', aggregate='count', title=''),
                    alt.Tooltip(field='Academic_Level', title='Academic Level')
                ],
                xOffset=alt.XOffset(field='Academic_Level', type='nominal'),
            )
            .add_params(selection)
            .properties(
                width=750
            )
        )

        # _chart_2 = alt.Chart(filtered_df).mark_bar(size=20).encode(
        #     y=alt.Y(field='Academic_Level', title='Academic Level', type='nominal', scale={'scheme': 'reds'}),
        #     color=alt.Color(field='Academic_Level', title='Academic Level', type='nominal', scale={'scheme': 'reds'}),
        #     x=alt.X(field='Academic_Level', aggregate='count', type='nominal', scale={'scheme': 'reds'}),
        #     tooltip=[
        #         alt.Tooltip(field='Academic_Level', title='Count of Records', aggregate='count')
        #     ],
        #     opacity=alt.condition(selection, alt.value(1), alt.value(0.2))
        # ).add_params(
        #     selection
        # ).properties(
        #     width=750
        # )

        academic_and_platform_comp = (
            (
                _chart_1 
                # & _chart_2
            )
            .properties(
                config={
                    'axis': {
                        'grid': True
                    }
                }
            )
            .configure(
                background='transparent' # Removes outer background color
            )
            .configure_axis(
                gridOpacity=0.25
            )
        )

        academic_and_platform_comp_json = academic_and_platform_comp.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "academic_and_platform_comp.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(academic_and_platform_comp_json)

        return academic_and_platform_comp

    academic_and_platform_comp()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def daily_usage_sleep_quality_relation():
        # replace _df with your data source

        # Create a selection that chooses the nearest point & selects based on x-value
        nearest = alt.selection_point(nearest=True, on="pointerover",
                                      fields=["Sleep_Quality_Score"], empty=False)

        line = (
            alt.Chart(filtered_df)
            .mark_line(color='#f6573f')
            .encode(
                x=alt.X(field='Sleep_Quality_Score', type='quantitative', title='Sleep Quality Score', axis=alt.Axis(format='d')),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Mean of Daily Usage (hours)', aggregate='mean'),
            )
        )

        when_near = alt.when(nearest)

        points = line.mark_point(color='#fcb49a').encode(
            opacity=when_near.then(alt.value(1)).otherwise(alt.value(0))
        )

        # Draw a rule at the location of the selection
        rules = alt.Chart(filtered_df).mark_rule(
            color="black",
            opacity=1
        ).encode(
            x=alt.X(field='Sleep_Quality_Score', type='quantitative', title='Sleep Quality Score'),
            opacity=when_near.then(alt.value(0.3)).otherwise(alt.value(0)),
            tooltip=[
                alt.Tooltip(field='Sleep_Quality_Score', format=',.0f', title='Sleep Quality Score'),
                alt.Tooltip(field='Daily_Usage_Hours', aggregate='mean', format=',.2f', title='Mean of Daily Usage (hours)'),
                alt.Tooltip(field='Sleep_Quality_Category', title='Sleep Quality Category')
            ]
        ).add_params(nearest)

        daily_usage_sleep_quality_relation = (
            alt.layer(
                line, points, rules
            )
            .properties(
                height=300,
                width='container',
                config={
                    'axis': {
                        'grid': True
                    }
                }
            )
            .configure(
                background='transparent', # Removes outer background color
            )
            .configure_axis(
                gridOpacity=0.25
            )
        )

        daily_usage_sleep_quality_relation_json = daily_usage_sleep_quality_relation.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "daily_usage_sleep_quality_relation.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(daily_usage_sleep_quality_relation_json)

        return daily_usage_sleep_quality_relation

    daily_usage_sleep_quality_relation()


@app.cell
def _(alt, current_dir, filtered_df, os):
    # replace _df with your data source

    def daily_usage_sleep_duration_relation():
        brush = alt.selection_interval()

        _chart_0 = (
            alt.Chart(filtered_df)
            .mark_circle(size=24, opacity=0.30)
            .encode(
                x=alt.X(
                    field='Sleep_Duration_Hours', 
                    type='quantitative', 
                    title='Sleep Duration (hours)',
                    scale=alt.Scale(zero=False, nice=True, padding=8)
                ),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Daily Usage (hours)', stack=False),
                color=alt.when(brush).then(
                    alt.Color(field='Age', title='Age (years)', type='quantitative', scale={'scheme': 'reds'}, legend=alt.Legend(type="gradient", gradientOpacity=1, tickMinStep=1))
                ).otherwise(alt.value("lightgray")),
                tooltip=[
                    alt.Tooltip(field='Sleep_Duration_Hours', format=',.2f', title='Sleep Duration (hours)'),
                    alt.Tooltip(field='Daily_Usage_Hours', format=',.2f', title='Daily Usage (hours)'),
                    alt.Tooltip(field='Age', title='Age (years)')
                ]
            )
            .add_params(brush)
            .properties(
                height=200,
                width=800,
                title=alt.TitleParams(
                    text="Daily Usage and Sleep Duration",
                    subtitle=(
                        f"Observational association; not evidence of causality. "
                        f"n = {filtered_df.height:,}. LOESS trend line for all records."
                    ),
                ),
            )
        )

        trend = (
            alt.Chart(filtered_df)
            .transform_loess(
                "Sleep_Duration_Hours",
                "Daily_Usage_Hours",
                bandwidth=0.5,
            )
            .mark_line(size=3, color='#7e0c11')
            .encode(
                x=alt.X("Sleep_Duration_Hours:Q"),
                y=alt.Y("Daily_Usage_Hours:Q"),
            )
        )

        _chart_1 = alt.layer(_chart_0, trend)

        _chart_2 = alt.Chart(filtered_df).mark_bar(size=20).encode(
            y=alt.Y(
                field='Age', 
                title='Age (years)', 
                type='nominal', 
                scale=alt.Scale(scheme='reds',reverse=True)
            ),
            color=alt.Color(field='Age', type='nominal', scale={'scheme': 'reds'}, legend=None),
            x=alt.X(field='Age', aggregate='count', type='nominal', scale={'scheme': 'reds'}),
            tooltip=[
                alt.Tooltip(field='Age', title='Count of Records', aggregate='count')
            ],
        ).transform_filter(
            brush
        ).properties(
            width=800
        )

        daily_usage_sleep_duration_relation = (
            (_chart_1 & _chart_2)
            .properties(
                config={
                    'axis': {
                        'grid': True
                    }
                }
            )
            .configure(
                background='transparent' # Removes outer background color
            )
            .configure_axis(
                gridOpacity=0.25
            )
        )

        daily_usage_sleep_duration_relation_json = daily_usage_sleep_duration_relation.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "daily_usage_sleep_duration_relation.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(daily_usage_sleep_duration_relation_json)

        return daily_usage_sleep_duration_relation

    daily_usage_sleep_duration_relation()


@app.cell
def _(alt, current_dir, filtered_df, os):

    # replace _df with your data source
    def daily_usage_mental_health_relation():
        brush = alt.selection_interval()

        _chart_0 = (
            alt.Chart(filtered_df)
            .mark_circle(size=24, opacity=0.30)
            .encode(
                x=alt.X(
                    field='Mental_Health_Index', 
                    type='quantitative', 
                    title='Mental Health Index', 
                    scale=alt.Scale(zero=False, nice=True, padding=8)
                ),
                y=alt.Y(
                    field='Daily_Usage_Hours', 
                    type='quantitative', 
                    title='Daily Usage (hours)', 
                    stack=False, 
                ),
                color=alt.when(brush).then(
                    alt.Color(field='Age', title='Age (years)', type='quantitative', scale={'scheme': 'reds'}, legend=alt.Legend(type="gradient", gradientOpacity=1, tickMinStep=1))
                ).otherwise(alt.value("lightgray")),
                tooltip=[
                    alt.Tooltip(field='Mental_Health_Index', format=',.0f', title='Mental Health Index'),
                    alt.Tooltip(field='Daily_Usage_Hours', format=',.2f', title='Daily Usage (hours)'),
                    alt.Tooltip(field='Age', title='Age (years)')
                ]
            )
            .add_params(brush)
            .properties(
                height=200,
                width=800,
                title=alt.TitleParams(
                    text="Daily Usage and Mental Health Index",
                    subtitle=(
                        f"Observational association; not evidence of causality. "
                        f"n = {filtered_df.height:,}. LOESS trend line for all records."
                    ),
                ),
            )
        )

        trend = (
            alt.Chart(filtered_df)
            .transform_loess(
                "Mental_Health_Index",
                "Daily_Usage_Hours",
                bandwidth=0.5,
            )
            .mark_line(size=3, color='#7e0c11')
            .encode(
                x=alt.X("Mental_Health_Index:Q"),
                y=alt.Y(
                    "Daily_Usage_Hours:Q",
                ),
            )
        )

        _chart_1 = alt.layer(_chart_0, trend)

        _chart_2 = alt.Chart(filtered_df).mark_bar(size=20).encode(
            y=alt.Y(
                field='Age', 
                title='Age (years)', 
                type='nominal', 
                scale=alt.Scale(scheme='reds',reverse=True)
            ),
            color=alt.Color(field='Age', type='nominal', scale={'scheme': 'reds'}, legend=None),
            x=alt.X(field='Age', aggregate='count', type='nominal', scale={'scheme': 'reds'}),
            tooltip=[
                alt.Tooltip(field='Age', title='Count of Records', aggregate='count')
            ],
        ).transform_filter(
            brush
        ).properties(
            width=800
        )

        daily_usage_mental_health_relation = (
            (_chart_1 & _chart_2)
            .properties(
                config={
                    'axis': {
                        'grid': True
                    }
                }
            )
            .configure(
                background='transparent' # Removes outer background color
            )
            .configure_axis(
                gridOpacity=0.25
            )
        )

        daily_usage_mental_health_relation_json = daily_usage_mental_health_relation.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "daily_usage_mental_health_relation.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(daily_usage_mental_health_relation_json)

        return daily_usage_mental_health_relation

    daily_usage_mental_health_relation()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def daily_usage_to_gender_and_device():
        # replace _df with your data source
        selection = alt.selection_point(fields=['Device_Type'], bind='legend')

        _chart_0 = (
            alt.Chart(filtered_df)
            .mark_bar()
            .encode(
                x=alt.X(field='Gender', type='nominal', title='Gender'),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Mean of Daily Usage (hours)', stack=False, aggregate='mean'),
                color=alt.Color(field='Device_Type', title='Device Type', type='nominal', scale={'scheme': 'reds'}),
                opacity=alt.when(selection).then(alt.value(1)).otherwise(alt.value(0.2)),
                tooltip=[
                    alt.Tooltip(field='Gender', title='Gender'),
                    alt.Tooltip(field='Daily_Usage_Hours', aggregate='mean', format=',.2f', title='Mean of Daily Usage (hours)'),
                    alt.Tooltip(field='Device_Type', title='Device Type')
                ],
                xOffset=alt.XOffset(field='Device_Type', type='nominal'),
            )
            .add_params(selection)
            .properties(
                width=750
            )
        )

        error_bars = (
            alt.Chart(filtered_df).mark_errorbar(
                extent='ci',
                color='#665c5a'
            )
            .encode(
                x=alt.X(field='Gender', type='nominal', title='Gender'),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Mean of Daily Usage (hours)', stack=False, aggregate='mean'),
                xOffset=alt.XOffset(field='Device_Type', type='nominal'),
            )
            .properties(
                width=750
            )
        )

        _chart_1 = alt.layer(_chart_0, error_bars)

        _chart_2 = alt.Chart(filtered_df).mark_bar(size=20).encode(
            y=alt.Y(field='Device_Type', title='Device Type', type='nominal', scale={'scheme': 'reds'}),
            color=alt.Color(field='Device_Type', title='Device Type', type='nominal', scale={'scheme': 'reds'}),
            x=alt.X(field='Device_Type', aggregate='count', type='nominal', scale={'scheme': 'reds'}),
            tooltip=[
                alt.Tooltip(field='Device_Type', title='Count of Records', aggregate='count')
            ],
            opacity=alt.condition(selection, alt.value(1), alt.value(0.2))
        ).add_params(
            selection
        ).properties(
            width=750
        )

        daily_usage_to_gender_and_device = (
            (_chart_1 & _chart_2)
            .properties(
                config={
                    'axis': {
                        'grid': True
                    }
                }
            )
            .configure(
                background='transparent' # Removes outer background color
            )
            .configure_axis(
                gridOpacity=0.25
            )
        )

        daily_usage_to_gender_and_device_json = daily_usage_to_gender_and_device.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "daily_usage_to_gender_and_device.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(daily_usage_to_gender_and_device_json)

        return daily_usage_to_gender_and_device

    daily_usage_to_gender_and_device()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def daily_usage_to_age_and_device():
        color_cols = filtered_df["Device_Type"].unique(maintain_order=True).to_list()
        # replace _df with your data source

        # Create a selection that chooses the nearest point & selects based on x-value
        nearest = alt.selection_point(nearest=True, on="pointerover",
                                      fields=["Age"], empty=False)

        line = (
            alt.Chart(filtered_df)
            .mark_line()
            .encode(
                x=alt.X(field='Age', type='quantitative', title='Age (years)', axis=alt.Axis(tickMinStep=1)),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Mean of Daily Usage (hours)', stack=False, aggregate='mean'),
                color=alt.Color(field='Device_Type', title='Device Type', type='nominal', scale={
                    'scheme': 'reds'
                })
            )
        )

        when_near = alt.when(nearest)

        points = line.mark_point(color='#fcb49a').encode(
            opacity=when_near.then(alt.value(1)).otherwise(alt.value(0))
        )

        # Draw a rule at the location of the selection
        rules = alt.Chart(filtered_df).transform_pivot(
            "Device_Type",
            value="Daily_Usage_Hours",
            groupby=["Age"]
        ).mark_rule(color="gray").encode(
            x=alt.X(field='Age', title='Age (years)', type='quantitative'),
            opacity=when_near.then(alt.value(0.3)).otherwise(alt.value(0)),
            tooltip=[alt.Tooltip(c, type="quantitative") for c in color_cols],
        ).add_params(nearest)

        daily_usage_to_age_and_device = (
            alt.layer(
                line, points, rules
            )
            .properties(
                height=300,
                width='container',
                config={
                    'axis': {
                        'grid': True
                    }
                }
            )
            .configure(
                background='transparent', # Removes outer background color
            )
            .configure_axis(
                gridOpacity=0.25
            )
        )

        daily_usage_to_age_and_device_json = daily_usage_to_age_and_device.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "daily_usage_to_age_and_device.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(daily_usage_to_age_and_device_json)

        return daily_usage_to_age_and_device

    daily_usage_to_age_and_device()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def usage_hist():
        hover = alt.selection_point(on='pointerover', clear='pointerout')

        usage_hist = alt.Chart(filtered_df).mark_bar(color='#f65840').encode(
            x=alt.X(field="Daily_Usage_Hours", type='quantitative', bin=alt.Bin(maxbins=20), title="Daily Usage (hours)"),
            y=alt.Y(field="Daily_Usage_Hours", aggregate='count', type='quantitative', title="Count of Records"),
            tooltip=[
                alt.Tooltip(field="Daily_Usage_Hours", type='quantitative', bin=alt.Bin(maxbins=20), title="Daily Usage (hours)"),
                alt.Tooltip(field="Daily_Usage_Hours", aggregate='count', type='quantitative', title="Count of Records")
            ],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            height=300,
            width='container',
            config={
                'axis': {
                    'grid': True
                }
            }
        ).configure(
            background='transparent', # Removes outer background color
        ).configure_axis(
            gridOpacity=0.25
        ).add_params(hover)

        usage_hist_json = usage_hist.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "usage_hist.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(usage_hist_json)

        return usage_hist

    usage_hist()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def impact_by_usage():
        usage_order = ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"]
        impact_order = ["Beneficial", "Neutral", "Negative"]
        impact_colors = ["#238b45", "#969696", "#cb181d"]

        hover = alt.selection_point(on='pointerover', clear='pointerout')

        impact_by_usage = alt.Chart(filtered_df).transform_aggregate(
            # jumlah record per kombinasi usage x impact
            Count='count()',
            groupby=["Daily_Usage_Category", "Overall_Impact"]
        ).transform_joinaggregate(
            # total record per kategori usage (penyebut persentase)
            Total='sum(Count)',
            groupby=["Daily_Usage_Category"]
        ).transform_calculate(
            Percentage='datum.Count / datum.Total'
        ).mark_bar().encode(
            y=alt.Y("Daily_Usage_Category:N", sort=usage_order, title="Daily usage"),
            x=alt.X("Count:Q", stack="normalize", axis=alt.Axis(format="%"), title="Share"),
            color=alt.Color("Overall_Impact:N", sort=impact_order, title="Overall Impact",
                            scale=alt.Scale(domain=impact_order, range=impact_colors)),
            tooltip=[
                alt.Tooltip("Daily_Usage_Category:N", title="Daily Usage Category"),
                alt.Tooltip("Overall_Impact:N", title="Overall Impact"),
                alt.Tooltip("Count:Q", title="Count of Records"),
                alt.Tooltip("Percentage:Q", title="Percentage", format=".1%"),
            ],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            height=300,
            width='container',
            config={'axis': {'grid': True}}
        ).configure(
            background='transparent',
        ).configure_axis(
            gridOpacity=0.25
        ).add_params(hover)

        impact_by_usage_json = impact_by_usage.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "impact_by_usage.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(impact_by_usage_json)

        return impact_by_usage

    impact_by_usage()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def corr_chart():
        numeric_cols = ["Age", "Daily_Usage_Hours", "Weekend_Extra_Hours",
                        "Sleep_Duration_Hours", "Sleep_Quality_Score",
                        "Perceived_Stress_Score", "Mental_Health_Index",
                        "Academic_Performance_GPA"]

        numeric_cols_renamed = ["Age", "Daily Usage (hours)", "Weekend Extra Hours",
                                "Sleep Duration (hours)", "Sleep Quality Score",
                                "Perceived Stress Score", "Mental Health Index",
                                "Academic Performance (GPA)"]

        hover = alt.selection_point(on='pointerover', clear='pointerout')

        filtered_df_new = filtered_df.to_pandas().rename(
            columns={numeric_cols[col]: numeric_cols_renamed[col] for col in range(len(numeric_cols))}
        )

        corr = (filtered_df_new[numeric_cols_renamed].corr().rename_axis("row").reset_index()
                .melt("row", var_name="column", value_name="r"))
        pairwise_n = (
            filtered_df_new[numeric_cols_renamed].notna().astype("int64").T
            .dot(filtered_df_new[numeric_cols_renamed].notna().astype("int64"))
            .rename_axis("row")
            .reset_index()
            .melt("row", var_name="column", value_name="pairwise_n")
        )
        corr = corr.merge(pairwise_n, on=["row", "column"], how="left")

        corr_chart = alt.Chart(corr).mark_rect().encode(
            x=alt.X("column:N", title='Column'), 
            y=alt.Y("row:N", title='Row'),
            color=alt.Color("r:Q", title="Correlation Coefficient", scale=alt.Scale(domain=[-1, 1], scheme="redblue")),
            tooltip=[
                alt.Tooltip("row:N", title="Row"), 
                alt.Tooltip("column:N", title="Column"), 
                alt.Tooltip("r:Q", title="Correlation Coefficient", format=".2f"),
                alt.Tooltip("pairwise_n:Q", title="Pairwise Valid n", format=",d"),
            ],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            height=350,
            width=350,
            config={
                'axis': {
                    'grid': True
                }
            }
        ).configure(
            background='transparent', # Removes outer background color
        ).configure_axis(
            gridOpacity=0.25
        ).add_params(hover)

        corr_chart_json = corr_chart.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "corr_chart.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(corr_chart_json)

        return corr_chart

    corr_chart()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def mental_box():
        usage_order = ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"]
        impact_order = ["Beneficial", "Neutral", "Negative"]

        mental_box = alt.Chart(filtered_df).mark_boxplot(size=24).encode(
            y=alt.Y("Daily_Usage_Category:N", sort=usage_order, title="Daily Usage"),
            x=alt.X("Mental_Health_Index:Q", title="Mental Health Index"),
            color=alt.Color("Daily_Usage_Category:N", sort=usage_order, title="Daily Usage", scale=alt.Scale(scheme='reds'), legend=None),
        ).properties(
            height=300,
            width='container',
            config={
                'axis': {
                    'grid': True
                }
            }
        ).configure(
            background='transparent', # Removes outer background color
        ).configure_axis(
            gridOpacity=0.25
        )

        mental_box_json = mental_box.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "mental_box.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(mental_box_json)

        return mental_box

    mental_box()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def platform_impact():
        impact_order = ["Beneficial", "Neutral", "Negative"]
        impact_colors = ["#238b45", "#969696", "#cb181d"]

        hover = alt.selection_point(on='pointerover', clear='pointerout')

        platform_impact = alt.Chart(filtered_df).transform_aggregate(
            # jumlah record per kombinasi platform x impact
            Count='count()',
            groupby=["Primary_Platform", "Overall_Impact"]
        ).transform_joinaggregate(
            # total record per platform (penyebut persentase + dasar sorting)
            Total='sum(Count)',
            groupby=["Primary_Platform"]
        ).transform_calculate(
            Percentage='datum.Count / datum.Total'
        ).mark_bar().encode(
            y=alt.Y(
                "Primary_Platform:N",
                sort=alt.EncodingSortField(field="Total", op="max", order="descending"),
                title="Platform"
            ),
            x=alt.X("Count:Q", stack="normalize", axis=alt.Axis(format="%"), title="Share"),
            color=alt.Color("Overall_Impact:N", title="Overall Impact", sort=impact_order,
                            scale=alt.Scale(domain=impact_order, range=impact_colors)),
            tooltip=[
                alt.Tooltip("Primary_Platform:N", title="Platform"),
                alt.Tooltip("Overall_Impact:N", title="Overall Impact"),
                alt.Tooltip("Count:Q", title="Count of Records"),
                alt.Tooltip("Percentage:Q", title="Percentage", format=".1%"),
            ],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            height=300,
            width='container',
            config={'axis': {'grid': True}}
        ).configure(
            background='transparent',
        ).configure_axis(
            gridOpacity=0.25
        ).add_params(hover)

        platform_impact_json = platform_impact.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "platform_impact.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(platform_impact_json)

        return platform_impact

    platform_impact()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def stress_by_comparison():
        comparison_order = ["Never", "Rarely", "Sometimes", "Frequently", "Always"]

        stress_by_comparison = alt.Chart(filtered_df).mark_boxplot(size=30).encode(
            y=alt.Y("Social_Comparison_Frequency:N", sort=comparison_order, title="Social Comparison"),
            x=alt.X("Perceived_Stress_Score:Q", title="Perceived Stress"),
            color=alt.Color("Social_Comparison_Frequency:N", sort=comparison_order, title="Social Comparison", scale=alt.Scale(scheme="reds"), legend=None),
        ).properties(
            height=300,
            width='container',
            config={
                'axis': {
                    'grid': True
                }
            }
        ).configure(
            background='transparent', # Removes outer background color
        ).configure_axis(
            gridOpacity=0.25
        )

        stress_by_comparison_json = stress_by_comparison.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "stress_by_comparison.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(stress_by_comparison_json)

        return stress_by_comparison

    stress_by_comparison()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def weekend_hist():
        # Define pointerover selection
        hover = alt.selection_point(on='pointerover', clear='pointerout')

        weekend_hist = alt.Chart(filtered_df).mark_bar(color='#f65840').encode(
            x=alt.X("Weekend_Extra_Hours:Q", bin=alt.Bin(step=0.5), title="Weekend Extra Hours"),
            y=alt.Y("count():Q", title="Count of Records"),
            tooltip=[
                alt.Tooltip("Weekend_Extra_Hours:Q", bin=alt.Bin(step=0.5), title="Weekend Extra Hours"),
                alt.Tooltip("count():Q", title="Count of Records")
            ],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            width='container',
            config={
                'axis': {
                    'grid': True
                }
            }
        ).configure(
            background='transparent', # Removes outer background color
        ).configure_axis(
            gridOpacity=0.25
        ).add_params(
            hover
        )

        weekend_hist_json = weekend_hist.to_json(format='vega')

        with open(
            os.path.join(current_dir, "..", "JSON", "weekend_hist.json"), 
            "w", encoding="utf-8"
        ) as f:
            f.write(weekend_hist_json)

        return weekend_hist

    weekend_hist()


@app.cell
def _(alt, current_dir, filtered_df, os, pl):
    def late_night_numeric_outcomes():
        outcome_fields = [
            "Sleep_Duration_Hours",
            "Mental_Health_Index",
            "Perceived_Stress_Score",
            "Academic_Performance_GPA",
        ]
        outcome_order = [
            "Sleep Duration (hours)",
            "Mental Health Index",
            "Perceived Stress Score",
            "Academic Performance (GPA)",
        ]
        outcome_columns = [
            ("Sleep_Duration_Hours", "Sleep Duration (hours)"),
            ("Mental_Health_Index", "Mental Health Index"),
            ("Perceived_Stress_Score", "Perceived Stress Score"),
            ("Academic_Performance_GPA", "Academic Performance (GPA)"),
        ]
        total_n = filtered_df.height

        def valid_n(column):
            return int(filtered_df.select(pl.col(column).drop_nulls().drop_nans().len()).item())

        valid_counts = {label: valid_n(column) for column, label in outcome_columns}
        subtitle = [
            "Compared by late-night usage; observational data, not causal evidence.",
            "Valid n (of " + f"{total_n:,}" + "): " + "; ".join(
                f"{label.split(' (')[0]} {valid_counts[label]:,}"
                for label in outcome_order
            ),
        ]

        count_records = []
        for _late_value, _late_label, _order in [(False, "No", 0), (True, "Yes", 1)]:
            _group = filtered_df.filter(pl.col("Late_Night_Usage") == _late_value)
            for _column, _outcome_label in outcome_columns:
                _valid = int(_group.select(pl.col(_column).drop_nulls().drop_nans().len()).item())
                count_records.append({
                    "Lookup_Key": f"{_outcome_label}|{_late_label}",
                    "Group_Label": f"{_late_label} (n = {_valid})" + ("; SMALL n" if _valid < 30 else ""),
                    "Group_Order": _order,
                })
        count_df = pl.DataFrame(count_records)

        late_night_numeric_outcomes = (
            alt.Chart(filtered_df)
            .transform_fold(outcome_fields, as_=["Outcome", "Value"])
            .transform_calculate(
                Outcome_Label=(
                    "datum.Outcome === 'Sleep_Duration_Hours' ? 'Sleep Duration (hours)' : "
                    "datum.Outcome === 'Mental_Health_Index' ? 'Mental Health Index' : "
                    "datum.Outcome === 'Perceived_Stress_Score' ? 'Perceived Stress Score' : "
                    "'Academic Performance (GPA)'"
                ),
                Late_Night_Label="datum.Late_Night_Usage ? 'Yes' : 'No'",
                Lookup_Key="datum.Outcome_Label + '|' + datum.Late_Night_Label",
            )
            .transform_lookup(
                lookup="Lookup_Key",
                from_=alt.LookupData(data=count_df, key="Lookup_Key", fields=["Group_Label", "Group_Order"]),
            )
            .transform_filter("isValid(datum.Value) && !isNaN(datum.Value)")
            .mark_boxplot(size=24)
            .encode(
                x=alt.X("Value:Q", title="Outcome Value", scale=alt.Scale(zero=False)),
                y=alt.Y("Group_Label:N", sort=alt.EncodingSortField(field="Group_Order", order="ascending"), title="Late-Night Usage"),
                row=alt.Row("Outcome_Label:N", sort=outcome_order, title=None),
                color=alt.Color("Late_Night_Label:N", title="Late-Night Usage", scale=alt.Scale(scheme="reds"), legend=None),
                tooltip=[
                    alt.Tooltip("Outcome_Label:N", title="Outcome"),
                    alt.Tooltip("Late_Night_Label:N", title="Late-Night Usage"),
                    alt.Tooltip("Value:Q", title="Value", format=",.2f"),
                ],
            )
            .properties(
                height=75,
                width=500,
                title=alt.TitleParams(text="Outcomes Compared by Late-Night Usage", subtitle=subtitle, anchor="middle"),
            )
            .resolve_scale(x="independent", y="independent")
            .configure(background="transparent")
            .configure_axis(gridOpacity=0.25)
        )

        late_night_numeric_outcomes_json = late_night_numeric_outcomes.to_json(format="vega")
        with open(os.path.join(current_dir, "..", "JSON", "late_night_numeric_outcomes.json"), "w", encoding="utf-8") as f:
            f.write(late_night_numeric_outcomes_json)
        return late_night_numeric_outcomes

    late_night_numeric_outcomes()


@app.cell
def _(alt, current_dir, filtered_df, os):
    def late_night_impact():
        impact_order = ["Beneficial", "Neutral", "Negative"]
        impact_colors = ["#238b45", "#969696", "#cb181d"]
        late_night_order = ["No", "Yes"]
        total_n = filtered_df.height

        hover = alt.selection_point(on='pointerover', clear='pointerout')

        late_night_impact = (
            alt.Chart(filtered_df)
            .transform_calculate(
                Late_Night_Label="datum.Late_Night_Usage ? 'Yes' : 'No'"
            )
            .transform_aggregate(
                Count="count()",
                groupby=["Late_Night_Label", "Overall_Impact"],
            )
            .transform_joinaggregate(
                Total="sum(Count)",
                groupby=["Late_Night_Label"],
            )
            .transform_calculate(
                Percentage="datum.Count / datum.Total"
            )
            .mark_bar()
            .encode(
                y=alt.Y(
                    "Late_Night_Label:N",
                    sort=late_night_order,
                    title="Late-Night Usage",
                ),
                x=alt.X(
                    "Count:Q",
                    stack="normalize",
                    axis=alt.Axis(format="%"),
                    title="Share",
                ),
                color=alt.Color(
                    "Overall_Impact:N",
                    sort=impact_order,
                    title="Overall Impact",
                    scale=alt.Scale(
                        domain=impact_order,
                        range=impact_colors,
                    ),
                ),
                tooltip=[
                    alt.Tooltip("Late_Night_Label:N", title="Late-Night Usage"),
                    alt.Tooltip("Overall_Impact:N", title="Overall Impact"),
                    alt.Tooltip("Total:Q", title="Group n", aggregate="max", format=",d"),
                    alt.Tooltip("Count:Q", title="Count of Records"),
                    alt.Tooltip(
                        "Percentage:Q",
                        title="Percentage",
                        format=".1%",
                    ),
                ],
                opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
            )
            .properties(
                height=250,
                width="container",
                title=alt.TitleParams(
                    text="Overall Impact Compared by Late-Night Usage",
                    subtitle=(
                        "Compared by late-night usage; observational data, not causal evidence. "
                        f"n = {total_n:,}."
                    ),
                ),
            )
            .configure(
                background="transparent",
            )
            .configure_axis(
                gridOpacity=0.25,
            )
            .add_params(
                hover
            )
        )

        late_night_impact_json = late_night_impact.to_json(format="vega")
        with open(
            os.path.join(current_dir, "..", "JSON", "late_night_impact.json"),
            "w",
            encoding="utf-8",
        ) as f:
            f.write(late_night_impact_json)

        return late_night_impact

    late_night_impact()


@app.cell
def _(alt, current_dir, filtered_df, os, pl):
    def outcome_distributions_by_usage():
        outcome_order = [
            "Sleep Duration (hours)",
            "Perceived Stress Score",
            "Academic Performance (GPA)",
        ]
        outcome_columns = [
            ("Sleep_Duration_Hours", "Sleep Duration (hours)"),
            ("Perceived_Stress_Score", "Perceived Stress Score"),
            ("Academic_Performance_GPA", "Academic Performance (GPA)"),
        ]
        outcome_fields = [column for column, _label in outcome_columns]
        usage_order = ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"]
        total_n = filtered_df.height

        def valid_n(column):
            return int(filtered_df.select(pl.col(column).drop_nulls().drop_nans().len()).item())

        valid_counts = {label: valid_n(column) for column, label in outcome_columns}
        subtitle = [
            "Compared by daily usage category; observational data, not causal evidence.",
            "Valid n (of " + f"{total_n:,}" + "): " + "; ".join(
                f"{label.split(' (')[0]} {valid_counts[label]:,}"
                for label in outcome_order
            ),
        ]

        count_records = []
        for _usage_label, _order in zip(usage_order, range(len(usage_order))):
            _group = filtered_df.filter(pl.col("Daily_Usage_Category") == _usage_label)
            for _column, _outcome_label in outcome_columns:
                _valid = int(_group.select(pl.col(_column).drop_nulls().drop_nans().len()).item())
                count_records.append({
                    "Lookup_Key": f"{_outcome_label}|{_usage_label}",
                    "Group_Label": f"{_usage_label} (n = {_valid})" + ("; SMALL n" if _valid < 30 else ""),
                    "Group_Order": _order,
                })
        count_df = pl.DataFrame(count_records)

        outcome_distributions_by_usage = (
            alt.Chart(filtered_df)
            .transform_fold(outcome_fields, as_=["Outcome", "Value"])
            .transform_calculate(
                Outcome_Label=(
                    "datum.Outcome === 'Sleep_Duration_Hours' ? 'Sleep Duration (hours)' : "
                    "datum.Outcome === 'Perceived_Stress_Score' ? 'Perceived Stress Score' : "
                    "'Academic Performance (GPA)'"
                ),
                Lookup_Key="datum.Outcome_Label + '|' + datum.Daily_Usage_Category",
            )
            .transform_lookup(
                lookup="Lookup_Key",
                from_=alt.LookupData(data=count_df, key="Lookup_Key", fields=["Group_Label", "Group_Order"]),
            )
            .transform_filter("isValid(datum.Value) && !isNaN(datum.Value)")
            .mark_boxplot(size=24)
            .encode(
                x=alt.X("Value:Q", title="Outcome Value", scale=alt.Scale(zero=False)),
                y=alt.Y("Group_Label:N", sort=alt.EncodingSortField(field="Group_Order", order="ascending"), title="Daily Usage Category"),
                row=alt.Row("Outcome_Label:N", sort=outcome_order, title=None),
                color=alt.Color("Daily_Usage_Category:N", sort=usage_order, title="Daily Usage Category", scale=alt.Scale(scheme="reds"), legend=None),
                tooltip=[
                    alt.Tooltip("Outcome_Label:N", title="Outcome"),
                    alt.Tooltip("Group_Label:N", title="Daily Usage Category"),
                    alt.Tooltip("Value:Q", title="Value", format=",.2f"),
                ],
            )
            .properties(
                height=150,
                width=500,
                title=alt.TitleParams(text="Outcome Distributions by Daily Usage Category", subtitle=subtitle, anchor="middle"),
            )
            .resolve_scale(x="independent", y="independent")
            .configure(background="transparent")
            .configure_axis(gridOpacity=0.25)
        )

        outcome_distributions_by_usage_json = outcome_distributions_by_usage.to_json(format="vega")
        with open(os.path.join(current_dir, "..", "JSON", "outcome_distributions_by_usage.json"), "w", encoding="utf-8") as f:
            f.write(outcome_distributions_by_usage_json)
        return outcome_distributions_by_usage

    outcome_distributions_by_usage()


if __name__ == "__main__":
    app.run()
