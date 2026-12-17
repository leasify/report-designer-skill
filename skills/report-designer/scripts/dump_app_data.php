<?php

/*
 * Dumpar rådata ur Leasify App som katalogen byggs av. Körs inifrån appen:
 *
 *   cd ~/dev/app && REPORT_DESIGNER_DUMP=/tmp/rd-dump php artisan tinker --execute="require '<sökväg>/dump_app_data.php';"
 *
 * Använd scripts/refresh_catalog.sh i stället för att köra filen direkt.
 * Läser bara. Tar med globala mallar och Leasifys delar, aldrig kundmallar.
 */

use App\Data\Ifrs\IfrsData\ContractData;
use App\Enums\ReportEnum;
use App\Models\ReportDesigner;
use App\Support\Reports\DtoKeyLabels;
use App\Support\Reports\DtoSkeleton;
use Illuminate\Support\Facades\Lang;

$out = getenv('REPORT_DESIGNER_DUMP');
if (! $out || ! is_dir($out)) {
    fwrite(STDERR, "REPORT_DESIGNER_DUMP måste peka på en befintlig katalog\n");

    return;
}

$json = JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT;
$leasifyCompanyId = 13;

// 1. Dto-skelettet: alla nycklar utan värden
file_put_contents("{$out}/skeleton.json", json_encode(DtoSkeleton::for('STANDARD'), $json));

// 2. Avtalens fält (skelettet har en tom avtalslista)
file_put_contents("{$out}/contract_fields.json", json_encode(array_keys(ContractData::from([])->toArray()), $json));

// 3. Kodformerna och rapporttyperna
file_put_contents("{$out}/report_codes_config.json", json_encode(config('report_codes'), $json));
file_put_contents("{$out}/report_types.json", json_encode(array_map(fn (ReportEnum $t): string => $t->value, ReportEnum::cases()), $json));

// 4. Språkfiler: etiketter, förklaringar och det som blir [trans.*]
$files = array_values(array_unique(array_merge(DtoKeyLabels::LANGUAGE_FILES, [
    'dto_helper', 'report_codes', 'forecast',
    'reports_intro', 'reports_summary', 'reports_consolidation', 'reports_conversion',
    'reports_contracts', 'reports_contracts_ended', 'reports_local_gaap', 'reports_rkrr5',
    'reports_translation_reserve',
])));

foreach (['sv', 'en'] as $locale) {
    $lang = [];
    foreach ($files as $file) {
        $translations = Lang::get($file, [], $locale);
        $lang[$file] = is_array($translations) ? $translations : [];
    }
    file_put_contents("{$out}/lang-{$locale}.json", json_encode($lang, $json));
}

// 5. Aktiva globala mallar och Leasifys delar
$designers = ReportDesigner::query()
    ->withoutGlobalScopes()
    ->where('is_active', true)
    ->where(function ($query) use ($leasifyCompanyId) {
        $query->where('is_global', true)
            ->orWhere(fn ($q) => $q->where('report_type', ReportEnum::PART->value)->where('company_id', $leasifyCompanyId));
    })
    ->orderBy('id')
    ->get();

$rows = [];
foreach ($designers as $designer) {
    $worksheets = [];
    foreach ($designer->spreadsheet?->worksheets ?? [] as $worksheet) {
        $sheet = $worksheet->toArray();
        // Inbäddade bilder (logotyper) är stora och ointressanta för katalogen
        foreach ($sheet['data'] as $y => $row) {
            foreach ((array) $row as $x => $value) {
                if (is_string($value) && str_starts_with($value, 'data:image')) {
                    $sheet['data'][$y][$x] = '(bild)';
                }
            }
        }
        $worksheets[] = $sheet;
    }

    $rows[] = [
        'id' => $designer->id,
        'name' => $designer->name,
        'description' => $designer->description,
        'report_type' => $designer->report_type,
        'language' => $designer->language,
        'is_global' => (bool) $designer->is_global,
        'is_default' => (bool) $designer->is_default,
        'worksheets' => $worksheets,
    ];
}
file_put_contents("{$out}/designers.json", json_encode($rows, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));

echo 'dumpade ' . count($rows) . " mallar och delar till {$out}\n";
