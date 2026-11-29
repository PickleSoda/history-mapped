<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

/**
 * The edit guard for generated relationship texts (relationship-texts:load):
 * the sha1 of the text the last load wrote, and the text it replaced.
 */
return new class extends Migration
{
    public function up(): void
    {
        Schema::table('relationships', function (Blueprint $table) {
            $table->string('description_sync', 40)->nullable();
            $table->text('description_before')->nullable();
        });
    }

    public function down(): void
    {
        Schema::table('relationships', function (Blueprint $table) {
            $table->dropColumn(['description_sync', 'description_before']);
        });
    }
};
