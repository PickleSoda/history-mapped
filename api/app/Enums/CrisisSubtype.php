<?php

declare(strict_types=1);

namespace App\Enums;

/** What kind of economic crisis an `event_economic_crisis` was. */
enum CrisisSubtype: string
{
    case FinancialCrisis = 'financial_crisis';
    case BankingCrisis = 'banking_crisis';
    case StockMarketCrash = 'stock_market_crash';
    case SpeculativeBubble = 'speculative_bubble';
    case CurrencyCrisis = 'currency_crisis';
    case Hyperinflation = 'hyperinflation';
    case DebtCrisis = 'debt_crisis';
    case Depression = 'depression';
    case SupplyShock = 'supply_shock';
    case Other = 'other';
}
