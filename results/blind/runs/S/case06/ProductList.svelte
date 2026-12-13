<script>
  import ProductCard from "./ProductCard.svelte";

  export let products = [];

  let sort = "popular";
  let savedIds = new Set();

  $: sorted = [...products].sort((a, b) => {
    if (sort === "price-asc") return (a.salePrice ?? a.price) - (b.salePrice ?? b.price);
    if (sort === "price-desc") return (b.salePrice ?? b.price) - (a.salePrice ?? a.price);
    return b.reviews - a.reviews;
  });

  function toggleSave(event) {
    const id = event.detail;
    savedIds.has(id) ? savedIds.delete(id) : savedIds.add(id);
    savedIds = savedIds;
  }

  function addToCart(event) {
    fetch("/api/cart", { method: "POST", body: JSON.stringify({ id: event.detail, qty: 1 }) });
  }
</script>

<section class="catalog">
  <header class="catalog-header">
    <div>
      <h2>Bestsellers in Home &amp; Kitchen</h2>
      <p class="subtitle">Handmade ceramics and linens from small studios across Puglia.</p>
    </div>
    <div class="sort">
      <label for="sort-select">Sort by</label>
      <select id="sort-select" bind:value={sort}>
        <option value="popular">Most popular</option>
        <option value="price-asc">Price: low to high</option>
        <option value="price-desc">Price: high to low</option>
      </select>
    </div>
  </header>

  <img src="/img/wave-divider.svg" alt="" class="divider" />

  <div class="grid">
    {#each sorted as product (product.id)}
      <ProductCard
        {product}
        saved={savedIds.has(product.id)}
        on:toggleSave={toggleSave}
        on:add={addToCart}
      />
    {/each}
  </div>

  <a class="view-all" href="/collections/home-kitchen">View all Home &amp; Kitchen bestsellers</a>
</section>

<style>
  .catalog {
    max-width: 1200px;
    margin: 0 auto;
    padding: var(--space-8) var(--space-4);
  }
  .catalog-header {
    display: flex;
    flex-wrap: wrap;
    align-items: flex-end;
    justify-content: space-between;
    gap: var(--space-4);
  }
  h2 {
    margin: 0;
    font-size: var(--text-2xl);
  }
  .subtitle {
    margin: var(--space-1) 0 0;
    color: var(--color-ink-muted);
  }
  .sort {
    display: flex;
    align-items: center;
    gap: var(--space-2);
    font-size: var(--text-sm);
  }
  .divider {
    display: block;
    width: 100%;
    margin: var(--space-6) 0;
  }
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
    gap: var(--space-6);
  }
  .view-all {
    display: inline-block;
    margin-top: var(--space-8);
    color: var(--color-brand);
    font-weight: 600;
  }
</style>
