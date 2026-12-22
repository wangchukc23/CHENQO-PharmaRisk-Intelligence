-- CHENQO PharmaRisk Intelligence
-- Analytical SQL Views

CREATE OR REPLACE VIEW vw_executive_kpis AS
SELECT
        (SELECT COUNT(*) FROM suppliers)
            AS total_suppliers,

        (SELECT COUNT(*) FROM products)
            AS total_products,

        (SELECT COUNT(DISTINCT country_code)
         FROM suppliers)
            AS supplier_countries,

        COUNT(*) AS total_shipments,

        SUM(disruption_flag)
            AS disrupted_shipments,

        ROUND(
            AVG(disruption_flag) * 100, 2
        ) AS disruption_rate_pct,

        ROUND(
            AVG(
                CASE
                    WHEN delay_days = 0 THEN 1
                    ELSE 0
                END
            ) * 100, 2
        ) AS on_time_delivery_pct,

        ROUND(AVG(delay_days), 2)
            AS average_delay_days,

        ROUND(SUM(shipment_value_usd), 2)
            AS total_shipment_value_usd,

        ROUND(SUM(freight_cost_usd), 2)
            AS total_freight_cost_usd,

        SUM(ordered_units)
            AS total_ordered_units,

        SUM(received_units)
            AS total_received_units,

        ROUND(
            100.0 * SUM(received_units)
            / NULLIF(SUM(ordered_units), 0),
            2
        ) AS shipment_fill_rate_pct,

        (SELECT SUM(shortage_units)
         FROM inventory)
            AS total_shortage_units

    FROM shipments;

CREATE OR REPLACE VIEW vw_monthly_shipments AS
SELECT
        CAST(
            DATE_TRUNC('month', order_date)
            AS DATE
        ) AS month,

        COUNT(*) AS shipment_count,

        SUM(disruption_flag)
            AS disrupted_shipments,

        ROUND(
            AVG(disruption_flag) * 100, 2
        ) AS disruption_rate_pct,

        ROUND(AVG(delay_days), 2)
            AS average_delay_days,

        ROUND(SUM(shipment_value_usd), 2)
            AS shipment_value_usd,

        ROUND(SUM(freight_cost_usd), 2)
            AS freight_cost_usd,

        SUM(ordered_units) AS ordered_units,

        SUM(received_units) AS received_units

    FROM shipments

    GROUP BY 1;

CREATE OR REPLACE VIEW vw_supplier_performance AS
WITH shipment_metrics AS (

        SELECT
            supplier_id,

            COUNT(*) AS shipment_count,

            SUM(disruption_flag)
                AS disrupted_shipments,

            ROUND(
                AVG(disruption_flag) * 100, 2
            ) AS disruption_rate_pct,

            ROUND(
                AVG(
                    CASE
                        WHEN delay_days = 0 THEN 1
                        ELSE 0
                    END
                ) * 100, 2
            ) AS observed_on_time_pct,

            ROUND(AVG(delay_days), 2)
                AS average_delay_days,

            ROUND(
                SUM(shipment_value_usd), 2
            ) AS shipment_value_usd,

            ROUND(
                100.0 * SUM(received_units)
                / NULLIF(SUM(ordered_units), 0),
                2
            ) AS fill_rate_pct

        FROM shipments
        GROUP BY supplier_id
    )

    SELECT
        s.*,
        c.country_name,
        c.region,
        c.country_risk_score,

        COALESCE(m.shipment_count, 0)
            AS shipment_count,

        COALESCE(m.disrupted_shipments, 0)
            AS disrupted_shipments,

        m.disruption_rate_pct,
        m.observed_on_time_pct,
        m.average_delay_days,

        COALESCE(m.shipment_value_usd, 0)
            AS shipment_value_usd,

        m.fill_rate_pct

    FROM suppliers s

    JOIN countries c
        ON s.country_code = c.country_code

    LEFT JOIN shipment_metrics m
        ON s.supplier_id = m.supplier_id;

CREATE OR REPLACE VIEW vw_country_exposure AS
WITH supplier_counts AS (

        SELECT
            country_code,
            COUNT(*) AS supplier_count
        FROM suppliers
        GROUP BY country_code

    ),

    shipment_metrics AS (

        SELECT
            origin_country AS country_code,

            COUNT(*) AS shipment_count,

            SUM(disruption_flag)
                AS disrupted_shipments,

            ROUND(
                AVG(disruption_flag) * 100, 2
            ) AS disruption_rate_pct,

            ROUND(AVG(delay_days), 2)
                AS average_delay_days,

            SUM(shipment_value_usd)
                AS shipment_value_usd

        FROM shipments
        GROUP BY origin_country

    )

    SELECT
        c.*,

        COALESCE(s.supplier_count, 0)
            AS supplier_count,

        COALESCE(m.shipment_count, 0)
            AS shipment_count,

        COALESCE(m.disrupted_shipments, 0)
            AS disrupted_shipments,

        m.disruption_rate_pct,
        m.average_delay_days,

        ROUND(
            COALESCE(m.shipment_value_usd, 0),
            2
        ) AS shipment_value_usd,

        ROUND(
            100.0
            * COALESCE(m.shipment_value_usd, 0)
            / NULLIF(
                SUM(
                    COALESCE(m.shipment_value_usd, 0)
                ) OVER (),
                0
            ),
            2
        ) AS procurement_exposure_pct

    FROM countries c

    LEFT JOIN supplier_counts s
        ON c.country_code = s.country_code

    LEFT JOIN shipment_metrics m
        ON c.country_code = m.country_code;

CREATE OR REPLACE VIEW vw_product_concentration AS
WITH concentration AS (

        SELECT
            product_id,

            COUNT(DISTINCT supplier_id)
                AS supplier_count,

            MAX(allocation_share)
                AS largest_supplier_share,

            SUM(
                POWER(allocation_share, 2)
            ) AS supplier_hhi,

            SUM(
                allocation_share
                * contract_unit_cost_usd
            ) AS weighted_unit_cost_usd

        FROM supply_contracts
        GROUP BY product_id
    )

    SELECT
        p.*,
        c.supplier_count,

        ROUND(
            c.largest_supplier_share * 100, 2
        ) AS largest_supplier_share_pct,

        ROUND(c.supplier_hhi, 4)
            AS supplier_hhi,

        ROUND(
            1.0 / NULLIF(c.supplier_hhi, 0),
            2
        ) AS effective_supplier_count,

        ROUND(c.weighted_unit_cost_usd, 2)
            AS weighted_unit_cost_usd,

        CASE
            WHEN c.supplier_hhi >= 0.50
                THEN 'High'
            WHEN c.supplier_hhi >= 0.40
                THEN 'Moderate'
            ELSE 'Low'
        END AS concentration_level

    FROM products p

    JOIN concentration c
        ON p.product_id = c.product_id;

CREATE OR REPLACE VIEW vw_latest_inventory AS
WITH ranked AS (

        SELECT
            *,

            ROW_NUMBER() OVER (
                PARTITION BY product_id
                ORDER BY month DESC
            ) AS rn

        FROM inventory
    )

    SELECT
        i.* EXCLUDE (rn),

        p.product_name,
        p.therapeutic_category,
        p.criticality,
        p.safety_stock_days,

        CASE
            WHEN i.closing_stock_units = 0
                THEN 'Stockout'
            WHEN i.days_of_inventory
                 < p.safety_stock_days
                THEN 'Below Safety Stock'
            ELSE 'Adequate'
        END AS inventory_status

    FROM ranked i

    JOIN products p
        ON i.product_id = p.product_id

    WHERE i.rn = 1;

CREATE OR REPLACE VIEW vw_monthly_shortages AS
SELECT
        month,

        SUM(demand_units) AS demand_units,

        SUM(fulfilled_units) AS fulfilled_units,

        SUM(shortage_units) AS shortage_units,

        SUM(closing_stock_units)
            AS closing_stock_units,

        ROUND(
            SUM(inventory_value_usd), 2
        ) AS inventory_value_usd,

        ROUND(
            100.0 * SUM(fulfilled_units)
            / NULLIF(SUM(demand_units), 0),
            2
        ) AS demand_fill_rate_pct,

        COUNT(*) FILTER (
            WHERE shortage_units > 0
        ) AS products_with_shortages

    FROM inventory

    GROUP BY month;

CREATE OR REPLACE VIEW vw_disruption_reasons AS
SELECT
        disruption_reason,

        COUNT(*) AS disruption_count,

        ROUND(AVG(delay_days), 2)
            AS average_delay_days,

        SUM(ordered_units - received_units)
            AS unreceived_units,

        ROUND(
            SUM(shipment_value_usd), 2
        ) AS affected_shipment_value_usd

    FROM shipments

    WHERE disruption_flag = 1

    GROUP BY disruption_reason;

CREATE OR REPLACE VIEW vw_prediction_dataset AS
SELECT
        sh.shipment_id,
        sh.order_date,

        sh.supplier_id,
        sh.product_id,

        sh.transport_mode,
        sh.planned_lead_time_days,
        sh.ordered_units,

        s.years_in_operation,
        s.annual_capacity_units,
        s.on_time_delivery_rate,
        s.quality_acceptance_rate,
        s.financial_stability_score,
        s.compliance_score,

        c.geopolitical_risk,
        c.logistics_risk,
        c.regulatory_risk,
        c.country_risk_score,

        p.criticality,
        p.cold_chain_required,
        p.therapeutic_category,

        sh.disruption_flag

    FROM shipments sh

    JOIN suppliers s
        ON sh.supplier_id = s.supplier_id

    JOIN countries c
        ON s.country_code = c.country_code

    JOIN products p
        ON sh.product_id = p.product_id;

CREATE OR REPLACE VIEW vw_financial_exposure AS
SELECT
        sh.product_id,

        p.product_name,
        p.therapeutic_category,
        p.criticality,

        COUNT(*) AS shipment_count,

        SUM(sh.disruption_flag)
            AS disrupted_shipments,

        ROUND(
            SUM(sh.shipment_value_usd), 2
        ) AS total_procurement_value_usd,

        ROUND(
            SUM(
                CASE
                    WHEN sh.disruption_flag = 1
                    THEN sh.shipment_value_usd
                    ELSE 0
                END
            ), 2
        ) AS disrupted_shipment_value_usd,

        SUM(
            sh.ordered_units - sh.received_units
        ) AS unreceived_units,

        ROUND(
            SUM(
                (sh.ordered_units - sh.received_units)
                * sc.contract_unit_cost_usd
            ), 2
        ) AS unreceived_goods_value_usd,

        ROUND(
            SUM(sh.freight_cost_usd), 2
        ) AS total_freight_cost_usd

    FROM shipments sh

    JOIN products p
        ON sh.product_id = p.product_id

    JOIN supply_contracts sc
        ON sh.contract_id = sc.contract_id

    GROUP BY
        sh.product_id,
        p.product_name,
        p.therapeutic_category,
        p.criticality;

