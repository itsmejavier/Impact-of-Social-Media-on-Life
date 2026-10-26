import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import polars as pl
    import pandas as pd
    import altair as alt
    import os
    import uuid
    from datetime import datetime

    return alt, os, pd, pl


@app.cell
def _(os):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return (current_dir,)


@app.cell
def _(current_dir, os, pd):
    Social_media_impact_on_life_pd = pd.read_csv(
        os.path.join(current_dir, "..", "CSV", "Social_media_impact_on_life.csv")
    )
    return (Social_media_impact_on_life_pd,)


@app.cell
def _(current_dir, os, pl):
    Social_media_impact_on_life = pl.read_csv(
        os.path.join(current_dir, "..", "CSV", "Social_media_impact_on_life.csv")
    ).with_columns(
        pl.when(
            pl.col("Daily_Usage_Hours") < 3
        ).then(
            pl.lit("<3 hours")
        ).when(
            (pl.col("Daily_Usage_Hours") >= 3) & (pl.col("Daily_Usage_Hours") < 5)
        ).then(
            pl.lit("3-<5 hours")
        ).when(
            (pl.col("Daily_Usage_Hours") >= 5) & (pl.col("Daily_Usage_Hours") < 7)
        ).then(
            pl.lit("5-<7 hours")
        ).when(
            (pl.col("Daily_Usage_Hours") >= 7) & (pl.col("Daily_Usage_Hours") < 10)
        ).then(
            pl.lit("7-<10 hours")
        ).when(
            pl.col("Daily_Usage_Hours") >= 10
        ).then(
            pl.lit("10+ hours")
        ).otherwise(
            None
        ).alias(
            "Daily_Usage_Category"
        )
    )

    Social_media_impact_on_life
    return (Social_media_impact_on_life,)


@app.cell(hide_code=True)
def _():
    # def second():
    #     # replace _df with your data source
    #     _chart = (
    #         alt.Chart(Social_media_impact_on_life)
    #         .mark_bar(size=27.5, stroke='white', color='#f6573f', strokeWidth=0.5)
    #         .encode(
    #             y=alt.Y(field='Age', title='Age (years)', type='quantitative', axis=alt.Axis(tickMinStep=1), scale=alt.Scale(reverse=True)),
    #             x=alt.X(field='Student_ID', type='nominal', aggregate='count'),
    #             tooltip=[
    #                 alt.Tooltip(field='Age', title='Age (years)', format=',.0f'),
    #                 alt.Tooltip(field='Student_ID', aggregate='count', title='')
    #             ]
    #         )
    #         .properties(
    #             height=365,
    #             width='container',
    #             config={
    #                 'axis': {
    #                     'grid': True
    #                 }
    #             }
    #         )
    #         .configure(
    #             background='transparent' # Removes outer background color
    #         )
    #         .configure_axis(
    #             gridOpacity=0.25
    #         )
    #     )
    #     return _chart

    # second()
    return


@app.cell(hide_code=True)
def _():
    # # replace _df with your data source
    # _chart = (
    #     alt.Chart(Social_media_impact_on_life)
    #     .mark_arc()
    #     .encode(
    #         color=alt.Color(field='Device_Type', title='Device Type', type='nominal', scale={
    #             'scheme': 'category20c'
    #         }),
    #         theta=alt.Theta(field='Late_Night_Usage', title='Valid of Late Night Usage', type='nominal', aggregate='valid'),
    #         tooltip=[
    #             alt.Tooltip(field='Late_Night_Usage', aggregate='valid', format=',.0f', title='Valid of Late Night Usage'),
    #             alt.Tooltip(field='Device_Type', title='Device Type')
    #         ]
    #     )
    #     .properties(
    #         height=300,
    #         width=300,
    #         config={
    #             'axis': {
    #                 'grid': True
    #             }
    #         }
    #     )
    #     .configure(
    #         background='transparent' # Removes outer background color
    #     )
    # )
    # _chart
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def daily_usage_gpa_relation():
        # replace _df with your data source
        brush = alt.selection_interval()
    
        _chart_1 = (
            alt.Chart(Social_media_impact_on_life)
            .mark_point()
            .encode(
                x=alt.X(field='Academic_Performance_GPA', type='quantitative', title='Academic Performance (GPA)'),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Daily Usage (hours)', stack=False),
                color=alt.when(brush).then(
                    alt.Color(field='Age', title='Age (years)', type='quantitative', scale={'scheme': 'reds'})
                ).otherwise(alt.value("lightgray")),
                tooltip=[
                    alt.Tooltip(field='Academic_Performance_GPA', format=',.2f', title='Academic Performance (GPA)'),
                    alt.Tooltip(field='Daily_Usage_Hours', format=',.2f', title='Daily Usage (hours)'),
                    alt.Tooltip(field='Age', title='Age (years)', format=',.0f'),
                    alt.Tooltip(field='Primary_Platform', title='Primary Platform')
                ]
            )
            .add_params(brush)
            .properties(width=750)
        )
    
        _chart_2 = alt.Chart(Social_media_impact_on_life).mark_bar(size=20).encode(
            y=alt.Y(field='Primary_Platform', type='nominal', scale={'scheme': 'reds'}),
            color=alt.Color(field='Primary_Platform', title='Primary Platform', type='nominal', scale={'scheme': 'reds'}),
            x=alt.X(field='Primary_Platform', aggregate='count', type='nominal', scale={'scheme': 'reds'}),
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
            'w'
        ) as f:
            f.write(daily_usage_gpa_relation_json)
    
        return daily_usage_gpa_relation

    daily_usage_gpa_relation()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def academic_and_platform_comp():
        # replace _df with your data source
        selection = alt.selection_point(fields=['Academic_Level'], bind='legend')
    
        _chart_1 = (
            alt.Chart(Social_media_impact_on_life)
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

        _chart_2 = alt.Chart(Social_media_impact_on_life).mark_bar(size=20).encode(
            y=alt.Y(field='Academic_Level', title='Academic Level', type='nominal', scale={'scheme': 'reds'}),
            color=alt.Color(field='Academic_Level', title='Academic Level', type='nominal', scale={'scheme': 'reds'}),
            x=alt.X(field='Academic_Level', aggregate='count', type='nominal', scale={'scheme': 'reds'}),
            tooltip=[
                alt.Tooltip(field='Academic_Level', title='Count of Records', aggregate='count')
            ],
            opacity=alt.condition(selection, alt.value(1), alt.value(0.2))
        ).add_params(
            selection
        ).properties(
            width=750
        )

        academic_and_platform_comp = (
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
    
        academic_and_platform_comp_json = academic_and_platform_comp.to_json(format='vega')
    
        with open(
            os.path.join(current_dir, "..", "JSON", "academic_and_platform_comp.json"), 
            'w'
        ) as f:
            f.write(academic_and_platform_comp_json)
    
        return academic_and_platform_comp

    academic_and_platform_comp()
    return


@app.cell(hide_code=True)
def _():
    # # replace _df with your data source
    # _chart = (
    #     alt.Chart(Social_media_impact_on_life)
    #     .mark_arc()
    #     .encode(
    #         color=alt.Color(field='Academic_Level', title='Academic Level', type='nominal', scale={
    #             'scheme': 'tableau20'
    #         }),
    #         theta=alt.Theta(field='Student_ID', type='nominal', aggregate='count'),
    #         tooltip=[
    #             alt.Tooltip(field='Student_ID', aggregate='count', format=',.0f', title=''),
    #             alt.Tooltip(field='Student_ID', aggregate='count', title=''),
    #             alt.Tooltip(field='Academic_Level', title='Academic Level')
    #         ]
    #     )
    #     .properties(
    #         height=300,
    #         width=300,
    #         config={
    #             'axis': {
    #                 'grid': True
    #             }
    #         }
    #     )
    #     .configure(
    #         background='transparent' # Removes outer background color
    #     )
    # )
    # _chart
    return


@app.cell(hide_code=True)
def _():
    # # replace _df with your data source
    # _chart = (
    #     alt.Chart(Social_media_impact_on_life)
    #     .mark_arc()
    #     .encode(
    #         color=alt.Color(field='Primary_Platform', title='Primary Platform', type='nominal', scale={
    #             'scheme': 'tableau20'
    #         }),
    #         theta=alt.Theta(field='Student_ID', type='nominal', aggregate='count'),
    #         tooltip=[
    #             alt.Tooltip(field='Student_ID', aggregate='count', format=',.0f', title=''),
    #             alt.Tooltip(field='Student_ID', aggregate='count', title=''),
    #             alt.Tooltip(field='Primary_Platform', title='Primary Platform')
    #         ]
    #     )
    #     .properties(
    #         height=300,
    #         width=300,
    #         config={
    #             'axis': {
    #                 'grid': True
    #             }
    #         }
    #     )
    #     .configure(
    #         background='transparent' # Removes outer background color
    #     )
    # )
    # _chart
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def daily_usage_sleep_quality_relation():
        # replace _df with your data source

        # Create a selection that chooses the nearest point & selects based on x-value
        nearest = alt.selection_point(nearest=True, on="pointerover",
                                      fields=["Sleep_Quality_Score"], empty=False)

        line = (
            alt.Chart(Social_media_impact_on_life)
            .mark_line(color='#f6573f')
            .encode(
                x=alt.X(field='Sleep_Quality_Score', type='quantitative', title='Sleep Quality Score'),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Mean of Daily Usage (hours)', aggregate='mean'),
            )
        )

        when_near = alt.when(nearest)

        points = line.mark_point(color='#fcb49a').encode(
            opacity=when_near.then(alt.value(1)).otherwise(alt.value(0))
        )

        # Draw a rule at the location of the selection
        rules = alt.Chart(Social_media_impact_on_life).mark_rule(color="white",opacity=1).encode(
            x=alt.X(field='Sleep_Quality_Score', type='quantitative', title='Sleep Quality Score'),
            opacity=when_near.then(alt.value(0.3)).otherwise(alt.value(0)),
            tooltip=[
                alt.Tooltip(field='Sleep_Quality_Score', format=',.0f', title='Sleep Quality Score'),
                alt.Tooltip(field='Daily_Usage_Hours', aggregate='mean', format=',.2f', title='Mean of Daily Usage (hours)')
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
            'w'
        ) as f:
            f.write(daily_usage_sleep_quality_relation_json)
    
        return daily_usage_sleep_quality_relation

    daily_usage_sleep_quality_relation()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    # replace _df with your data source

    def daily_usage_sleep_duration_relation():
        brush = alt.selection_interval()

        _chart_1 = (
            alt.Chart(Social_media_impact_on_life)
            .mark_point()
            .encode(
                x=alt.X(field='Sleep_Duration_Hours', type='quantitative', title='Sleep Duration (hours)'),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Daily Usage (hours)', stack=False),
                color=alt.when(brush).then(
                    alt.Color(field='Age', title='Age (years)', type='quantitative', scale={'scheme': 'reds'})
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
                width=800
            )
        )

        _chart_2 = alt.Chart(Social_media_impact_on_life).mark_bar(size=20).encode(
            y=alt.Y(field='Age', title='Age (years)', type='nominal', scale={'scheme': 'reds'}),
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
            'w'
        ) as f:
            f.write(daily_usage_sleep_duration_relation_json)
    
        return daily_usage_sleep_duration_relation

    daily_usage_sleep_duration_relation()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    # replace _df with your data source
    def daily_usage_mental_health_relation():
        brush = alt.selection_interval()

        _chart_1 = (
            alt.Chart(Social_media_impact_on_life)
            .mark_point()
            .encode(
                x=alt.X(field='Mental_Health_Index', type='quantitative', title='Mental Health Index'),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Daily Usage (hours)', stack=False),
                color=alt.when(brush).then(
                    alt.Color(field='Age', title='Age (years)', type='quantitative', scale={'scheme': 'reds'})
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
                width=800
            )
        )

        _chart_2 = alt.Chart(Social_media_impact_on_life).mark_bar(size=20).encode(
            y=alt.Y(field='Age', title='Age (years)', type='nominal', scale={'scheme': 'reds'}),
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
            'w'
        ) as f:
            f.write(daily_usage_mental_health_relation_json)
    
        return daily_usage_mental_health_relation

    daily_usage_mental_health_relation()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def daily_usage_to_gender_and_device():
        # replace _df with your data source
        selection = alt.selection_point(fields=['Device_Type'], bind='legend')

        _chart_1 = (
            alt.Chart(Social_media_impact_on_life)
            .mark_bar()
            .encode(
                x=alt.X(field='Gender', type='nominal', title='Gender'),
                y=alt.Y(field='Daily_Usage_Hours', type='quantitative', title='Mean of Daily Usage (hours)', stack=False, aggregate='mean'),
                color=alt.when(selection).then(
                    alt.Color(field='Device_Type', title='Device Type', type='nominal', scale={'scheme': 'reds'})
                ).otherwise(alt.value("lightgray")),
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

        _chart_2 = alt.Chart(Social_media_impact_on_life).mark_bar(size=20).encode(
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
            'w'
        ) as f:
            f.write(daily_usage_to_gender_and_device_json)
    
        return daily_usage_to_gender_and_device

    daily_usage_to_gender_and_device()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def daily_usage_to_age_and_device():
        color_cols = Social_media_impact_on_life["Device_Type"].unique(maintain_order=True).to_list()
        # replace _df with your data source

        # Create a selection that chooses the nearest point & selects based on x-value
        nearest = alt.selection_point(nearest=True, on="pointerover",
                                      fields=["Age"], empty=False)
    
        line = (
            alt.Chart(Social_media_impact_on_life)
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
        rules = alt.Chart(Social_media_impact_on_life).transform_pivot(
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
            'w'
        ) as f:
            f.write(daily_usage_to_age_and_device_json)
    
        return daily_usage_to_age_and_device

    daily_usage_to_age_and_device()
    return


@app.cell
def _(alt, pl):
    kpi = pl.DataFrame({
        "metric": ["Record", "Mean daily usage", "Mean sleep", "Beneficial share"],
        "label": ["4,500", "5.30 h", "6.70 h", "81.8%"],
    })

    alt.Chart(kpi).mark_text(size=24, align="left").encode(
        y=alt.Y("metric:N", axis=None), text="label:N"
    )
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def usage_hist():
        hover = alt.selection_point(on='pointerover', clear='pointerout')
    
        usage_hist = alt.Chart(Social_media_impact_on_life).mark_bar().encode(
            x=alt.X(field="Daily_Usage_Hours", type='quantitative', bin=alt.Bin(maxbins=20), title="Daily Usage (hours)"),
            y=alt.Y(field="Daily_Usage_Hours", aggregate='count', type='quantitative', title="Count of Records"),
            color=alt.Color(field="Daily_Usage_Hours", aggregate='count', type='quantitative', title="Daily Usage (hours)", scale=alt.Scale(scheme='reds'), legend=None),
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
            'w'
        ) as f:
            f.write(usage_hist_json)
    
        return usage_hist
    
    usage_hist()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def impact_by_usage():
        usage_order = ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"]
        impact_order = ["Beneficial", "Neutral", "Negative"]

        hover = alt.selection_point(on='pointerover', clear='pointerout')
    
        impact_by_usage = alt.Chart(Social_media_impact_on_life).mark_bar().encode(
            y=alt.Y("Daily_Usage_Category:N", sort=usage_order, title="Daily usage"),
            x=alt.X("count():Q", stack="normalize", axis=alt.Axis(format="%"), title="Share"),
            color=alt.Color("Overall_Impact:N", sort=impact_order, title="Overall Impact", scale=alt.Scale(scheme='reds')),
            tooltip=[
                alt.Tooltip("Daily_Usage_Category:N", title="Daily Usage Category"),
                alt.Tooltip("Overall_Impact:N", title="Overall Impact"),
                alt.Tooltip("count():Q", title="Count of Records")
            ],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            height=100,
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
    
        impact_by_usage_json = impact_by_usage.to_json(format='vega')
    
        with open(
            os.path.join(current_dir, "..", "JSON", "impact_by_usage.json"), 
            'w'
        ) as f:
            f.write(impact_by_usage_json)
    
        return impact_by_usage

    impact_by_usage()
    return


@app.cell
def _(Social_media_impact_on_life_pd, alt, current_dir, os):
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
    
        Social_media_impact_on_life_pd_new = Social_media_impact_on_life_pd.rename(
            columns={numeric_cols[col]: numeric_cols_renamed[col] for col in range(len(numeric_cols))}
        )
    
        corr = (Social_media_impact_on_life_pd_new[numeric_cols_renamed].corr().rename_axis("row").reset_index()
                .melt("row", var_name="column", value_name="r"))
    
        corr_chart = alt.Chart(corr).mark_rect().encode(
            x=alt.X("column:N"), 
            y="row:N",
            color=alt.Color("r:Q", scale=alt.Scale(domain=[-1, 1], scheme="redblue")),
            tooltip=["row:N", "column:N", alt.Tooltip("r:Q", format=".2f")],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            height=300,
            width=300,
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
            'w'
        ) as f:
            f.write(corr_chart_json)
    
        return corr_chart

    corr_chart()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def mental_box():
        usage_order = ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"]
        impact_order = ["Beneficial", "Neutral", "Negative"]

        mental_box = alt.Chart(Social_media_impact_on_life).mark_boxplot(size=24,color="white").encode(
            y=alt.Y("Daily_Usage_Category:N", sort=usage_order, title="Daily Usage"),
            x=alt.X("Mental_Health_Index:Q", title="Mental Health Index"),
            color=alt.Color("Daily_Usage_Category:N", sort=usage_order, title="Daily Usage", scale=alt.Scale(scheme='reds'), legend=None),
        ).properties(
            height=125,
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
            'w'
        ) as f:
            f.write(mental_box_json)
    
        return mental_box

    mental_box()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def platform_impact():
        impact_order = ["Beneficial", "Neutral", "Negative"]

        hover = alt.selection_point(on='pointerover', clear='pointerout')
    
        platform_impact = alt.Chart(Social_media_impact_on_life).mark_bar().encode(
            y=alt.Y("Primary_Platform:N", sort="-x", title="Platform"),
            x=alt.X("count():Q", stack="normalize", axis=alt.Axis(format="%"), title="Share"),
            color=alt.Color("Overall_Impact:N", title="Overall Impact", sort=impact_order, scale=alt.Scale(scheme='reds')),
            tooltip=[
                alt.Tooltip("Primary_Platform:N", title="Platform"), 
                alt.Tooltip("Overall_Impact:N", title="Overall Impact"), 
                alt.Tooltip("count():Q", title="Count of Records")
            ],
            opacity=alt.condition(hover, alt.value(1), alt.value(0.75))
        ).properties(
            height=100,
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

        platform_impact_json = platform_impact.to_json(format='vega')
    
        with open(
            os.path.join(current_dir, "..", "JSON", "platform_impact.json"), 
            'w'
        ) as f:
            f.write(platform_impact_json)
    
        return platform_impact

    platform_impact()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def stress_by_comparison():
        comparison_order = ["Never", "Rarely", "Sometimes", "Frequently", "Always"]
    
        stress_by_comparison = alt.Chart(Social_media_impact_on_life).mark_boxplot(color="white").encode(
            y=alt.Y("Social_Comparison_Frequency:N", sort=comparison_order, title="Social Comparison"),
            x=alt.X("Perceived_Stress_Score:Q", title="Perceived Stress"),
            color=alt.Color("Social_Comparison_Frequency:N", sort=comparison_order, title="Social Comparison", scale=alt.Scale(scheme="reds"), legend=None),
        ).properties(
            height=100,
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
            'w'
        ) as f:
            f.write(stress_by_comparison_json)
    
        return stress_by_comparison

    stress_by_comparison()
    return


@app.cell
def _(Social_media_impact_on_life, alt, current_dir, os):
    def weekend_hist():
        # Define pointerover selection
        hover = alt.selection_point(on='pointerover', clear='pointerout')
    
        weekend_hist = alt.Chart(Social_media_impact_on_life).mark_bar().encode(
            x=alt.X("Weekend_Extra_Hours:Q", bin=alt.Bin(step=0.5), title="Weekend Extra Hours"),
            y=alt.Y("count():Q", title="Count of Records"),
            color=alt.Color("count():Q", title="Count of Records", scale=alt.Scale(scheme="reds"), legend=None),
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
            'w'
        ) as f:
            f.write(weekend_hist_json)
    
        return weekend_hist

    weekend_hist()
    return


if __name__ == "__main__":
    app.run()
